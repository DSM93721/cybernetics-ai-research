"""H90: sweep damped-EWC lambda at matched ctrl-A for N_B=5 vs N_B=100."""

import json
import pathlib
import sys
import time

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE))
from h89 import intervene as h  # noqa: E402
import calibrate_capacity as c  # noqa: E402


SEEDS = list(range(500, 520))
LAMBDAS = [3, 10, 30, 100, 300]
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


def setup_seed(seed):
    da = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    db = h.dirs_b()
    rng = np.random.default_rng(seed)
    ap, at = h.make_pool(rng, da, POOL)
    rngv = np.random.default_rng(400000 + seed)
    av, _ = h.make_pool(rngv, da, VAL, 1)
    rngb = np.random.default_rng(500000 + seed)
    bp, bt = h.make_pool(rngb, db, POOL)
    rngbv = np.random.default_rng(600000 + seed)
    bv, _ = h.make_pool(rngbv, db, VAL, 1)
    rngf = np.random.default_rng(920000 + seed)
    fp, _ = h.make_pool(rngf, da, IND_FISHER, 1)
    xa_tr, ya = h.take(ap, NA), np.repeat(np.arange(c.C), NA)
    xa_test, xb_test = at.reshape(-1, c.D), bt.reshape(-1, c.D)
    xa_val, xb_val = av.reshape(-1, c.D), bv.reshape(-1, c.D)
    y_test = np.repeat(np.arange(c.C), TEST)
    y_val = np.repeat(np.arange(c.C), VAL)
    yf = np.repeat(np.arange(c.C), IND_FISHER)
    xb5, yb5 = h.take(bp, 5), np.repeat(np.arange(c.C), 5)
    xb100, yb100 = h.take(bp, 100), np.repeat(np.arange(c.C), 100)
    c.STEPS = 300
    c.LR = 0.1
    c.LAM = 100.0
    p = c.train(xa_tr, ya, c.init(np.random.default_rng(720000 + seed), HIDDEN))
    abefore = c.acc(xa_test, y_test, p)
    snap = tuple(a.copy() for a in p)
    fish = c.fisher(fp.reshape(-1, c.D), yf, p)
    c.LR = LR
    return {
        "p": p, "snap": snap, "fish": fish, "abefore": abefore,
        "xa_val": xa_val, "xb_val": xb_val, "y_val": y_val,
        "xa_test": xa_test, "xb_test": xb_test, "y_test": y_test,
        "xb5": xb5, "yb5": yb5, "xb100": xb100, "yb100": yb100,
    }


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
        "ctrl_A": ca, "ctrl_B": cb, "ctrl": ctrl_avg, "ctrl_C": c.acc(d["xb_test"], d["y_test"], ctrl),
        "ewc": {},
    }
    for lam in LAMBDAS:
        c.LR = LR
        c.STEPS = stop
        c.LAM = float(lam)
        assert c.LR == LR and c.LAM == float(lam)
        ewc = c.train(xb, yb, d["p"], mode="ewc", snap=d["snap"], fish=d["fish"])
        ea = c.acc(d["xa_test"], d["y_test"], ewc)
        eb = c.acc(d["xb_test"], d["y_test"], ewc)
        ev = 0.5 * (ea + eb)
        arm["ewc"][str(lam)] = {
            "A": ea, "B": eb, "avg": ev, "G": ev - ctrl_avg,
            "deltaA": ea - ca, "deltaB": eb - cb,
        }
    c.LAM = 100.0
    return arm


def run_seed(seed):
    d = setup_seed(seed)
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
            f"G100 {row['nb5']['ewc']['100']['G']:.4f}/{row['nb100']['ewc']['100']['G']:.4f} "
            f"elapsed {time.time()-started:.1f}s",
            flush=True,
        )
    summary = {}
    for arm in ("nb5", "nb100"):
        base_keys = ("ctrl_A", "ctrl_B", "ctrl", "T_B", "val_ctrl_A")
        s = {k: float(np.mean([r[arm][k] for r in rows])) for k in base_keys}
        s["ctrl_C"] = float(np.mean([r[arm]["ctrl_C"] for r in rows]))
        s["ewc"] = {}
        for lam in LAMBDAS:
            lk = str(lam)
            s["ewc"][lk] = {
                key: float(np.mean([r[arm]["ewc"][lk][key] for r in rows]))
                for key in ("A", "B", "avg", "G", "deltaA", "deltaB")
            }
            s["ewc"][lk]["G_values"] = [float(r[arm]["ewc"][lk]["G"]) for r in rows]
        summary[arm] = s
    paired = {}
    for lam in LAMBDAS:
        lk = str(lam)
        paired[f"G_nb100_minus_nb5_lam{lam}"] = [
            float(r["nb100"]["ewc"][lk]["G"] - r["nb5"]["ewc"][lk]["G"]) for r in rows
        ]
    for arm in ("nb100", "nb5"):
        for lam in LAMBDAS:
            if lam == 100:
                continue
            paired[f"G_{arm}_lam{lam}_minus_lam100"] = [
                float(r[arm]["ewc"][str(lam)]["G"] - r[arm]["ewc"]["100"]["G"]) for r in rows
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
            "lambdas": LAMBDAS, "ind_fisher": IND_FISHER, "H": HIDDEN,
        },
        "summary": summary, "paired": paired, "rows": rows,
        "elapsed_seconds": float(time.time() - started),
    }
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"nb5": summary["nb5"]["ewc"], "nb100": summary["nb100"]["ewc"]}, indent=2), flush=True)


if __name__ == "__main__":
    main()
