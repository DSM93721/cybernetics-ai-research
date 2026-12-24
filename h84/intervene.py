"""H84: fixed A/N_A/Fisher, vary B sample size and B training steps."""

import json
import pathlib
import sys
import time

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE / "h79"))
import calibrate_capacity as c  # noqa: E402


THETA = 60.0
SEEDS = list(range(300, 320))
NA = 100
NB_VALUES = [5, 100]
TB_VALUES = [50, 300, 600]
POOL = 100
TEST = 200
IND_FISHER = 200
HIDDEN = 32


def dirs_b():
    th = np.deg2rad(THETA)
    e = np.eye(c.D)
    return [3.0 * (np.cos(th) * e[k] + np.sin(th) * e[(k + 1) % c.C]) for k in range(c.C)]


def make_pool(rng, dirs, n_per_class, n_test=TEST):
    tr = np.stack([rng.normal(dirs[k], 1.0, (n_per_class, c.D)) for k in range(c.C)])
    te = np.stack([rng.normal(dirs[k], 1.0, (n_test, c.D)) for k in range(c.C)])
    return tr, te


def take(pool, n):
    return pool[:, :n, :].reshape(-1, c.D)


def main():
    started = time.time()
    da = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    db = dirs_b()
    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        ap, at = make_pool(rng, da, POOL)
        rngb = np.random.default_rng(500000 + seed)
        bp, bt = make_pool(rngb, db, POOL)
        rngf = np.random.default_rng(920000 + seed)
        fp, _ = make_pool(rngf, da, IND_FISHER, 1)
        xa_tr, ya = take(ap, NA), np.repeat(np.arange(c.C), NA)
        xa_test, xb_test = at.reshape(-1, c.D), bt.reshape(-1, c.D)
        y_test = np.repeat(np.arange(c.C), TEST)
        yf = np.repeat(np.arange(c.C), IND_FISHER)
        xf = fp.reshape(-1, c.D)
        c.STEPS = 300
        p = c.train(xa_tr, ya, c.init(np.random.default_rng(720000 + seed), HIDDEN))
        abefore = c.acc(xa_test, y_test, p)
        snap = tuple(a.copy() for a in p)
        fish = c.fisher(xf, yf, p)
        for nb in NB_VALUES:
            xb_tr = take(bp, nb)
            yb = np.repeat(np.arange(c.C), nb)
            for tb in TB_VALUES:
                c.STEPS = tb
                row = {"seed": seed, "theta": THETA, "N_B": nb, "T_B": tb, "accA_before": abefore}
                for mode in ("ctrl", "ewc"):
                    out = c.train(xb_tr, yb, p, mode=mode, snap=snap, fish=fish)
                    aa = c.acc(xa_test, y_test, out)
                    ab = c.acc(xb_test, y_test, out)
                    row[f"avg_{mode}"] = (aa + ab) / 2.0
                    row[f"accA_{mode}"] = aa
                    row[f"accB_{mode}"] = ab
                row["gain"] = row["avg_ewc"] - row["avg_ctrl"]
                rows.append(row)
                print(row, flush=True)
        c.STEPS = 300
        checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")

    summary = {}
    for nb in NB_VALUES:
        for tb in TB_VALUES:
            rr = [x for x in rows if x["N_B"] == nb and x["T_B"] == tb]
            summary[f"{nb}|{tb}"] = {
                "N_B": nb, "T_B": tb, "n": len(rr),
                "mean_accA_before": float(np.mean([x["accA_before"] for x in rr])),
                "mean_ctrl": float(np.mean([x["avg_ctrl"] for x in rr])),
                "mean_ewc": float(np.mean([x["avg_ewc"] for x in rr])),
                "mean_gain": float(np.mean([x["gain"] for x in rr])),
                "mean_accA_ctrl": float(np.mean([x["accA_ctrl"] for x in rr])),
                "mean_accB_ctrl": float(np.mean([x["accB_ctrl"] for x in rr])),
                "mean_accA_ewc": float(np.mean([x["accA_ewc"] for x in rr])),
                "mean_accB_ewc": float(np.mean([x["accB_ewc"] for x in rr])),
                "gain_values": [float(x["gain"]) for x in rr],
            }
    paired = {}
    for nb in NB_VALUES:
        for tb in TB_VALUES:
            rr = [x for x in rows if x["N_B"] == nb and x["T_B"] == tb]
            paired[f"G_{nb}_{tb}"] = [float(x["gain"]) for x in rr]
            paired[f"ctrl_{nb}_{tb}"] = [float(x["avg_ctrl"]) for x in rr]
    paired["H84a_100_600_minus_100_50"] = [
        float(a - b) for a, b in zip(paired["G_100_600"], paired["G_100_50"])
    ]
    paired["H84b_600_100_minus_600_5"] = [
        float(a - b) for a, b in zip(paired["G_100_600"], paired["G_5_600"])
    ]
    paired["H84c_300_100_minus_300_5"] = [
        float(a - b) for a, b in zip(paired["G_100_300"], paired["G_5_300"])
    ]
    paired["ctrl_100_50_minus_100_600"] = [
        float(a - b) for a, b in zip(paired["ctrl_100_50"], paired["ctrl_100_600"])
    ]
    out = {
        "config": {
            "seeds": SEEDS, "theta": THETA, "N_A": NA,
            "N_B_values": NB_VALUES, "T_B_values": TB_VALUES,
            "ind_fisher_per_class": IND_FISHER, "H": HIDDEN,
            "steps_A": 300, "EWC_lambda": c.LAM,
            "pool_per_class": POOL, "test_per_class": TEST,
            "r": 0.169, "U": 0.7436,
        },
        "summary": summary, "paired": paired, "rows": rows,
        "elapsed_seconds": float(time.time() - started),
    }
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
