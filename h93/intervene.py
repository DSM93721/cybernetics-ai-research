"""H93: true-step trajectory sweep for selective EWC masks at fixed lr and N_B=100."""

import json
import pathlib
import sys
import time

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE))
from h89 import intervene as h  # noqa: E402
from h90 import intervene as h90  # noqa: E402
import calibrate_capacity as c  # noqa: E402


SEEDS = list(range(560, 580))
T_CHECK = [100, 200, 400, 800, 1600]
T_MAX = max(T_CHECK)
LR = 0.01
LAMBDA = 100.0
THETA = h.THETA
NA = h.NA
NB = 100
IND_FISHER = h.IND_FISHER
HIDDEN = h.HIDDEN
PATHS = ("ctrl", "all", "hidden", "head")


def train_path(x, y, p0, snap, fish, path):
    """Train one B trajectory for T_MAX steps; return metrics at each checkpoint."""
    assert path in PATHS
    assert c.LR == LR and c.LAM == LAMBDA
    w1, b1, w2, b2 = [a.copy() for a in p0]
    yh = c.onehot(y)
    n = len(x)
    evals = {}
    finite = True
    for step in range(1, T_MAX + 1):
        z1, a1, pp = c.fwd(x, (w1, b1, w2, b2))
        dz2 = (pp - yh) / n
        gw2 = a1.T @ dz2
        gb2 = dz2.sum(0)
        dz1 = (dz2 @ w2.T) * (z1 > 0)
        gw1 = x.T @ dz1
        gb1 = dz1.sum(0)
        if path in ("all", "hidden"):
            w1a, b1a, w2a, b2a = snap
            fw1, fb1, fw2, fb2 = fish
            gw1 += c.damped(fw1) * (w1 - w1a)
            gb1 += c.damped(fb1) * (b1 - b1a)
        if path in ("all", "head"):
            w1a, b1a, w2a, b2a = snap
            fw1, fb1, fw2, fb2 = fish
            gw2 += c.damped(fw2) * (w2 - w2a)
            gb2 += c.damped(fb2) * (b2 - b2a)
        w1 -= LR * gw1
        b1 -= LR * gb1
        w2 -= LR * gw2
        b2 -= LR * gb2
        if not all(np.isfinite(a).all() for a in (w1, b1, w2, b2)):
            finite = False
            break
        if step in T_CHECK:
            params = (w1, b1, w2, b2)
            a = c.acc(XA_TEST, Y_TEST, params)
            b = c.acc(XB_TEST, Y_TEST, params)
            evals[str(step)] = {"A": a, "B": b, "avg": 0.5 * (a + b)}
    return evals, finite


def run_seed(seed):
    d = h90.setup_seed(seed)
    global XA_TEST, XB_TEST, Y_TEST
    XA_TEST, XB_TEST, Y_TEST = d["xa_test"], d["xb_test"], d["y_test"]
    c.LR = LR
    c.LAM = LAMBDA
    assert c.LR == LR and c.LAM == LAMBDA
    paths = {}
    finite = {}
    for path in PATHS:
        evals, ok = train_path(d["xb100"], d["yb100"], d["p"], d["snap"], d["fish"], path)
        paths[path] = evals
        finite[path] = ok
    arms = {}
    if all(finite[p] and len(paths[p]) == len(T_CHECK) for p in PATHS):
        for t in T_CHECK:
            tk = str(t)
            ctrl = paths["ctrl"][tk]
            arms[tk] = {"ctrl_A": ctrl["A"], "ctrl_B": ctrl["B"], "ctrl": ctrl["avg"], "ewc": {}}
            for mask in ("all", "hidden", "head"):
                m = paths[mask][tk]
                arms[tk]["ewc"][mask] = {
                    "A": m["A"], "B": m["B"], "avg": m["avg"], "G": m["avg"] - ctrl["avg"],
                    "deltaA": m["A"] - ctrl["A"], "deltaB": m["B"] - ctrl["B"],
                }
    return {
        "seed": seed, "theta": THETA, "N_B": NB, "accA_before": d["abefore"],
        "finite": finite, "arms": arms,
    }


def main():
    started = time.time()
    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
        row = run_seed(seed)
        rows.append(row)
        checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
        a = row["arms"]
        if a:
            print(
                f"seed {seed} D200 {a['200']['ewc']['hidden']['G']-a['200']['ewc']['all']['G']:+.4f} "
                f"D1600 {a['1600']['ewc']['hidden']['G']-a['1600']['ewc']['all']['G']:+.4f} "
                f"G200 all {a['200']['ewc']['all']['G']:+.4f} "
                f"elapsed {time.time()-started:.1f}s", flush=True
            )
        else:
            print(f"seed {seed} INVALID finite={row['finite']} elapsed {time.time()-started:.1f}s", flush=True)
    summary = {"by_T": {}}
    valid = [r for r in rows if r["arms"]]
    for t in T_CHECK:
        tk = str(t)
        s = {"ctrl_A": float(np.mean([r["arms"][tk]["ctrl_A"] for r in valid])),
             "ctrl_B": float(np.mean([r["arms"][tk]["ctrl_B"] for r in valid])),
             "ctrl": float(np.mean([r["arms"][tk]["ctrl"] for r in valid])),
             "ewc": {}}
        for mask in ("all", "hidden", "head"):
            s["ewc"][mask] = {
                key: float(np.mean([r["arms"][tk]["ewc"][mask][key] for r in valid]))
                for key in ("A", "B", "avg", "G", "deltaA", "deltaB")
            }
            s["ewc"][mask]["G_values"] = [
                float(r["arms"][tk]["ewc"][mask]["G"]) for r in valid
            ]
        summary["by_T"][tk] = s
    paired = {}
    for t in T_CHECK:
        tk = str(t)
        paired[f"D_{tk}"] = [
            float(r["arms"][tk]["ewc"]["hidden"]["G"] - r["arms"][tk]["ewc"]["all"]["G"])
            for r in valid
        ]
        paired[f"head_minus_all_{tk}"] = [
            float(r["arms"][tk]["ewc"]["head"]["G"] - r["arms"][tk]["ewc"]["all"]["G"])
            for r in valid
        ]
    paired["D200_minus_D1600"] = [
        float(x - y) for x, y in zip(paired["D_200"], paired["D_1600"])
    ]
    out = {
        "config": {"seeds": SEEDS, "theta": THETA, "N_A": NA, "N_B": NB,
                   "lr": LR, "lambda": LAMBDA, "T_check": T_CHECK,
                   "paths": PATHS, "ind_fisher": IND_FISHER, "H": HIDDEN},
        "summary": summary, "paired": paired, "rows": rows,
        "valid_rows": len(valid), "elapsed_seconds": float(time.time() - started),
    }
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
