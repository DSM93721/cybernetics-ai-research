"""H91: selective damped-EWC parameter masks at matched ctrl-A."""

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


SEEDS = list(range(520, 540))
MASKS = ("all", "hidden", "head")
LAMBDA = 100.0
THETA = h.THETA
LR = h.LR
TARGET = h.TARGET
BURN_IN = h.BURN_IN
MAX_STEPS = h.MAX_STEPS
CHECK_EVERY = h.CHECK_EVERY
NA = h.NA
POOL = h.POOL
TEST = h.TEST
VAL = h.VAL
IND_FISHER = h.IND_FISHER
HIDDEN = h.HIDDEN


def train_selective(x, y, p, snap, fish, mask):
    """Damped EWC with layer-selective Fisher penalty."""
    assert mask in MASKS
    assert c.LAM == LAMBDA
    w1, b1, w2, b2 = [a.copy() for a in p]
    yh = c.onehot(y)
    n = len(x)
    for _ in range(c.STEPS):
        z1, a1, pp = c.fwd(x, (w1, b1, w2, b2))
        dz2 = (pp - yh) / n
        gw2 = a1.T @ dz2
        gb2 = dz2.sum(0)
        dz1 = (dz2 @ w2.T) * (z1 > 0)
        gw1 = x.T @ dz1
        gb1 = dz1.sum(0)
        w1a, b1a, w2a, b2a = snap
        fw1, fb1, fw2, fb2 = fish
        if mask in ("all", "hidden"):
            gw1 += c.damped(fw1) * (w1 - w1a)
            gb1 += c.damped(fb1) * (b1 - b1a)
        if mask in ("all", "head"):
            gw2 += c.damped(fw2) * (w2 - w2a)
            gb2 += c.damped(fb2) * (b2 - b2a)
        w1 -= c.LR * gw1
        b1 -= c.LR * gb1
        w2 -= c.LR * gw2
        b2 -= c.LR * gb2
    return w1, b1, w2, b2


def run_arm(nb, xb, yb, d):
    c.LR = LR
    assert c.LR == LR
    ctrl, stop, val, crossed = h.train_ctrl_until_val(
        xb, yb, d["p"], d["xa_val"], d["y_val"], TARGET
    )
    ca = c.acc(d["xa_test"], d["y_test"], ctrl)
    cb = c.acc(d["xb_test"], d["y_test"], ctrl)
    ctrl_avg = 0.5 * (ca + cb)
    arm = {
        "N_B": nb, "T_B": stop, "crossed": crossed, "val_ctrl_A": val,
        "ctrl_A": ca, "ctrl_B": cb, "ctrl": ctrl_avg, "ewc": {},
    }
    for mask in MASKS:
        c.LR = LR
        c.STEPS = stop
        c.LAM = LAMBDA
        assert c.LR == LR and c.LAM == LAMBDA
        ewc = train_selective(xb, yb, d["p"], d["snap"], d["fish"], mask)
        ea = c.acc(d["xa_test"], d["y_test"], ewc)
        eb = c.acc(d["xb_test"], d["y_test"], ewc)
        ev = 0.5 * (ea + eb)
        arm["ewc"][mask] = {
            "A": ea, "B": eb, "avg": ev, "G": ev - ctrl_avg,
            "deltaA": ea - ca, "deltaB": eb - cb,
        }
    return arm


def run_seed(seed):
    d = h90.setup_seed(seed)
    return {
        "seed": seed, "theta": THETA, "accA_before": d["abefore"],
        "nb5": run_arm(5, d["xb5"], d["yb5"], d),
        "nb100": run_arm(100, d["xb100"], d["yb100"], d),
    }


def main():
    started = time.time()
    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
        row = run_seed(seed)
        rows.append(row)
        checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
        print(
            f"seed {seed} T5 {row['nb5']['T_B']} T100 {row['nb100']['T_B']} "
            f"G100 all/hidden/head {row['nb100']['ewc']['all']['G']:.4f}/"
            f"{row['nb100']['ewc']['hidden']['G']:.4f}/{row['nb100']['ewc']['head']['G']:.4f} "
            f"elapsed {time.time()-started:.1f}s",
            flush=True,
        )
    summary = {}
    for arm in ("nb5", "nb100"):
        s = {k: float(np.mean([r[arm][k] for r in rows]))
             for k in ("ctrl_A", "ctrl_B", "ctrl", "T_B", "val_ctrl_A")}
        s["ewc"] = {}
        for mask in MASKS:
            s["ewc"][mask] = {
                key: float(np.mean([r[arm]["ewc"][mask][key] for r in rows]))
                for key in ("A", "B", "avg", "G", "deltaA", "deltaB")
            }
            s["ewc"][mask]["G_values"] = [float(r[arm]["ewc"][mask]["G"]) for r in rows]
        summary[arm] = s
    paired = {}
    for arm in ("nb5", "nb100"):
        for mask in ("hidden", "head"):
            paired[f"G_{arm}_{mask}_minus_all"] = [
                float(r[arm]["ewc"][mask]["G"] - r[arm]["ewc"]["all"]["G"]) for r in rows
            ]
        for mask in ("hidden", "head"):
            paired[f"deltaB_{arm}_{mask}_minus_all"] = [
                float(r[arm]["ewc"][mask]["deltaB"] - r[arm]["ewc"]["all"]["deltaB"]) for r in rows
            ]
            paired[f"deltaA_{arm}_{mask}_minus_all"] = [
                float(r[arm]["ewc"][mask]["deltaA"] - r[arm]["ewc"]["all"]["deltaA"]) for r in rows
            ]
    paired["ctrlA_nb100_minus_nb5"] = [
        float(r["nb100"]["ctrl_A"] - r["nb5"]["ctrl_A"]) for r in rows
    ]
    paired["ctrlB_nb100_minus_nb5"] = [
        float(r["nb100"]["ctrl_B"] - r["nb5"]["ctrl_B"]) for r in rows
    ]
    paired["T_B_nb5"] = [int(r["nb5"]["T_B"]) for r in rows]
    paired["T_B_nb100"] = [int(r["nb100"]["T_B"]) for r in rows]
    paired["censored_nb5"] = [r["seed"] for r in rows if not r["nb5"]["crossed"]]
    out = {
        "config": {
            "seeds": SEEDS, "theta": THETA, "N_A": NA, "N_B": [5, 100],
            "lr": LR, "target_ctrlA_val": TARGET, "burn_in": BURN_IN,
            "max_steps": MAX_STEPS, "check_every": CHECK_EVERY,
            "lambda": LAMBDA, "masks": MASKS, "ind_fisher": IND_FISHER, "H": HIDDEN,
        },
        "summary": summary, "paired": paired, "rows": rows,
        "elapsed_seconds": float(time.time() - started),
    }
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({a: summary[a]["ewc"] for a in ("nb5", "nb100")}, indent=2), flush=True)


if __name__ == "__main__":
    main()
