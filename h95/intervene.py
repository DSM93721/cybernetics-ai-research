"""H95: cross-validate fb80 retention feedback on theta=45 and N_B=5."""

import json
import pathlib
import sys
import time

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE))
from h89 import intervene as h  # noqa: E402
from h94 import intervene as h94  # noqa: E402
import calibrate_capacity as c  # noqa: E402


SETTINGS = {
    "S1_theta45_NB100": {"seeds": list(range(620, 640)), "theta": 45.0, "nb": 100},
    "S2_theta60_NB5": {"seeds": list(range(640, 660)), "theta": 60.0, "nb": 5},
}
T_CHECK = [100, 200, 400, 800, 1600]
LR = 0.01
LAMBDA = 100.0
NA = 100
IND_FISHER = 200
HIDDEN = 32
PATHS = ("ctrl", "all", "hidden", "fb80")


def dirs_b(theta):
    th = np.deg2rad(theta)
    e = np.eye(c.D)
    return [3.0 * (np.cos(th) * e[k] + np.sin(th) * e[(k + 1) % c.C]) for k in range(c.C)]


def setup(seed, theta, nb):
    da = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    db = dirs_b(theta)
    rng = np.random.default_rng(seed)
    ap, at = h.make_pool(rng, da, h.POOL)
    rngv = np.random.default_rng(400000 + seed)
    av, _ = h.make_pool(rngv, da, h.VAL, 1)
    rngb = np.random.default_rng(500000 + seed)
    bp, bt = h.make_pool(rngb, db, h.POOL)
    rngf = np.random.default_rng(920000 + seed)
    fp, _ = h.make_pool(rngf, da, IND_FISHER, 1)
    xa_tr, ya = h.take(ap, NA), np.repeat(np.arange(c.C), NA)
    xa_test, xb_test = at.reshape(-1, c.D), bt.reshape(-1, c.D)
    xa_val = av.reshape(-1, c.D)
    y_val = np.repeat(np.arange(c.C), h.VAL)
    y_test = np.repeat(np.arange(c.C), h.TEST)
    yf = np.repeat(np.arange(c.C), IND_FISHER)
    xb, yb = h.take(bp, nb), np.repeat(np.arange(c.C), nb)
    c.STEPS = 300
    c.LR = 0.1
    c.LAM = 100.0
    p = c.train(xa_tr, ya, c.init(np.random.default_rng(720000 + seed), HIDDEN))
    abefore = c.acc(xa_test, y_test, p)
    snap = tuple(a.copy() for a in p)
    fish = c.fisher(fp.reshape(-1, c.D), yf, p)
    c.LR = LR
    c.LAM = LAMBDA
    return {
        "p": p, "snap": snap, "fish": fish, "abefore": abefore,
        "xa_val": xa_val, "y_val": y_val, "xa_test": xa_test, "xb_test": xb_test, "y_test": y_test,
        "xb": xb, "yb": yb, "theta": theta, "nb": nb, "nk": nb,
    }


def run_seed(seed, theta, nb):
    d = setup(seed, theta, nb)
    paths = {}
    finite = {}
    switch = None
    for path in PATHS:
        evals, ok, sw = h94.train_path(d["xb"], d["yb"], d["p"], d["snap"], d["fish"], path, d)
        paths[path] = evals
        finite[path] = ok
        if path == "fb80":
            switch = sw
    arms = {}
    if all(finite[p] and len(paths[p]) == len(T_CHECK) for p in PATHS):
        for t in T_CHECK:
            tk = str(t)
            ctrl = paths["ctrl"][tk]
            arms[tk] = {"ctrl_A": ctrl["A"], "ctrl_B": ctrl["B"], "ctrl": ctrl["avg"], "ewc": {}}
            for mask in ("all", "hidden", "fb80"):
                m = paths[mask][tk]
                arms[tk]["ewc"][mask] = {
                    "A": m["A"], "B": m["B"], "avg": m["avg"], "G": m["avg"] - ctrl["avg"],
                    "deltaA": m["A"] - ctrl["A"], "deltaB": m["B"] - ctrl["B"],
                }
    return {
        "seed": seed, "theta": theta, "N_B": nb, "accA_before": d["abefore"],
        "finite": finite, "switch_fb80": switch, "arms": arms,
    }


def summarize(rows):
    valid = [r for r in rows if r["arms"]]
    summary = {"by_T": {}, "switches": {}}
    for t in T_CHECK:
        tk = str(t)
        s = {"ctrl_A": float(np.mean([r["arms"][tk]["ctrl_A"] for r in valid])),
             "ctrl_B": float(np.mean([r["arms"][tk]["ctrl_B"] for r in valid])),
             "ctrl": float(np.mean([r["arms"][tk]["ctrl"] for r in valid])),
             "ewc": {}}
        for mask in ("all", "hidden", "fb80"):
            s["ewc"][mask] = {
                key: float(np.mean([r["arms"][tk]["ewc"][mask][key] for r in valid]))
                for key in ("A", "B", "avg", "G", "deltaA", "deltaB")
            }
            s["ewc"][mask]["G_values"] = [float(r["arms"][tk]["ewc"][mask]["G"]) for r in valid]
        summary["by_T"][tk] = s
    sw = [r["switch_fb80"] for r in valid]
    summary["switches"]["fb80"] = {
        "values": sw, "n_triggered": sum(x is not None for x in sw),
        "mean": float(np.mean([x for x in sw if x is not None])) if any(x is not None for x in sw) else None,
    }
    paired = {}
    for t in T_CHECK:
        tk = str(t)
        paired[f"G_fb80_minus_all_{tk}"] = [
            float(r["arms"][tk]["ewc"]["fb80"]["G"] - r["arms"][tk]["ewc"]["all"]["G"])
            for r in valid
        ]
        paired[f"G_hidden_minus_all_{tk}"] = [
            float(r["arms"][tk]["ewc"]["hidden"]["G"] - r["arms"][tk]["ewc"]["all"]["G"])
            for r in valid
        ]
    return summary, paired, valid


def main():
    started = time.time()
    all_rows = {}
    out = {"config": {"settings": SETTINGS, "lr": LR, "lambda": LAMBDA,
                      "T_check": T_CHECK, "feedback_threshold": 0.80,
                      "check_every": 10, "paths": PATHS}, "settings": {}}
    for name, cfg in SETTINGS.items():
        rows = []
        checkpoint = HERE / f"checkpoint-{name}.json"
        for seed in cfg["seeds"]:
            row = run_seed(seed, cfg["theta"], cfg["nb"])
            rows.append(row)
            checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
            a = row["arms"]
            if a:
                print(
                    f"{name} seed {seed} sw {row['switch_fb80']} "
                    f"G1600 all/fb80 {a['1600']['ewc']['all']['G']:.4f}/"
                    f"{a['1600']['ewc']['fb80']['G']:.4f} "
                    f"G100 fb-all {a['100']['ewc']['fb80']['G']-a['100']['ewc']['all']['G']:+.4f} "
                    f"elapsed {time.time()-started:.1f}s", flush=True
                )
            else:
                print(f"{name} seed {seed} INVALID {row['finite']} elapsed {time.time()-started:.1f}s", flush=True)
        summary, paired, valid = summarize(rows)
        out["settings"][name] = {"summary": summary, "paired": paired,
                                  "rows": rows, "valid_rows": len(valid)}
        all_rows[name] = rows
    out["elapsed_seconds"] = float(time.time() - started)
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({n: out["settings"][n]["summary"] for n in SETTINGS}, indent=2), flush=True)


if __name__ == "__main__":
    main()
