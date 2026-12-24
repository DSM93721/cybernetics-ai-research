"""H89: common lr=.01 and common control-A target for N_B=5 vs N_B=100."""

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
SEEDS = list(range(480, 500))
CAL_SEEDS = [560, 561, 562]
LR = 0.01
TARGET = 0.60
BURN_IN = 100
MAX_STEPS = 8000
CHECK_EVERY = 5
NA = 100
POOL = 100
TEST = 200
VAL = 500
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


def train_ctrl_until_val(x, y, p0, xa_val, yval, target, max_steps=None, check_every=CHECK_EVERY):
    if max_steps is None:
        max_steps = MAX_STEPS
    w1, b1, w2, b2 = [a.copy() for a in p0]
    yh = c.onehot(y)
    n = len(x)
    for step in range(1, max_steps + 1):
        z1, a1, pp = c.fwd(x, (w1, b1, w2, b2))
        dz2 = (pp - yh) / n
        gw2 = a1.T @ dz2
        gb2 = dz2.sum(0)
        dz1 = (dz2 @ w2.T) * (z1 > 0)
        gw1 = x.T @ dz1
        gb1 = dz1.sum(0)
        w1 = w1 - c.LR * gw1
        b1 = b1 - c.LR * gb1
        w2 = w2 - c.LR * gw2
        b2 = b2 - c.LR * gb2
        if step >= BURN_IN and step % check_every == 0:
            va = c.acc(xa_val, yval, (w1, b1, w2, b2))
            if va <= target:
                return (w1, b1, w2, b2), step, va, True
    va = c.acc(xa_val, yval, (w1, b1, w2, b2))
    return (w1, b1, w2, b2), max_steps, va, False


def one_arm(name, nb, xb, yb, p, snap, fish, xa_tr, ya, xa_val, y_val, xa_test, xb_test, y_test):
    assert c.LR == LR, f"one_arm expected lr={LR}, got {c.LR}"
    ctrl, stop, val, crossed = train_ctrl_until_val(xb, yb, p, xa_val, y_val, TARGET)
    c.STEPS = stop
    c.LR = LR
    ewc = c.train(xb, yb, p, mode="ewc", snap=snap, fish=fish)
    ca, cb = c.acc(xa_test, y_test, ctrl), c.acc(xb_test, y_test, ctrl)
    ea, eb = c.acc(xa_test, y_test, ewc), c.acc(xb_test, y_test, ewc)
    cv, ev = 0.5 * (ca + cb), 0.5 * (ea + eb)
    return {
        "N_B": nb, "T_B": stop, "crossed": crossed, "val_ctrl_A": val,
        "ctrl_A": ca, "ctrl_B": cb, "ctrl": cv,
        "ewc_A": ea, "ewc_B": eb, "ewc": ev,
        "G": ev - cv,
    }


def run_seed(seed, calibration=False):
    da = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    db = dirs_b()
    rng = np.random.default_rng(seed)
    ap, at = make_pool(rng, da, POOL)
    rngv = np.random.default_rng(400000 + seed)
    av, _ = make_pool(rngv, da, VAL, 1)
    rngb = np.random.default_rng(500000 + seed)
    bp, bt = make_pool(rngb, db, POOL)
    rngbv = np.random.default_rng(600000 + seed)
    bv, _ = make_pool(rngbv, db, VAL, 1)
    rngf = np.random.default_rng(920000 + seed)
    fp, _ = make_pool(rngf, da, IND_FISHER, 1)
    xa_tr, ya = take(ap, NA), np.repeat(np.arange(c.C), NA)
    xa_test, xb_test = at.reshape(-1, c.D), bt.reshape(-1, c.D)
    xa_val = av.reshape(-1, c.D)
    y_test = np.repeat(np.arange(c.C), TEST)
    y_val = np.repeat(np.arange(c.C), VAL)
    yf = np.repeat(np.arange(c.C), IND_FISHER)
    xb5, yb5 = take(bp, 5), np.repeat(np.arange(c.C), 5)
    xb100, yb100 = take(bp, 100), np.repeat(np.arange(c.C), 100)
    c.STEPS = 300
    c.LR = 0.1
    p = c.train(xa_tr, ya, c.init(np.random.default_rng(720000 + seed), HIDDEN))
    abefore = c.acc(xa_test, y_test, p)
    snap = tuple(a.copy() for a in p)
    fish = c.fisher(fp.reshape(-1, c.D), yf, p)
    c.LR = LR

    if calibration:
        ctrl5, stop5, val5, crossed5 = train_ctrl_until_val(xb5, yb5, p, xa_val, y_val, TARGET)
        ctrl100, stop100, val100, crossed100 = train_ctrl_until_val(xb100, yb100, p, xa_val, y_val, TARGET)
        return {
            "seed": seed, "accA_before": abefore,
            "nb5": {"T_B": stop5, "val_ctrl_A": val5, "crossed": crossed5},
            "nb100": {"T_B": stop100, "val_ctrl_A": val100, "crossed": crossed100},
        }

    arms = {}
    for name, nb, xb, yb in (("nb5", 5, xb5, yb5), ("nb100", 100, xb100, yb100)):
        arms[name] = one_arm(name, nb, xb, yb, p, snap, fish, xa_tr, ya, xa_val, y_val, xa_test, xb_test, y_test)
    return {"seed": seed, "theta": THETA, "accA_before": abefore, **arms}


def main():
    started = time.time()
    if "--calibration" in sys.argv:
        rows = []
        for seed in CAL_SEEDS:
            row = run_seed(seed, calibration=True)
            rows.append(row)
            print(json.dumps(row), flush=True)
        (HERE / "calibration.json").write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
        return

    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
        row = run_seed(seed)
        rows.append(row)
        checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
        print(
            f"seed {seed} T5 {row['nb5']['T_B']} T100 {row['nb100']['T_B']} "
            f"ctrlA {row['nb5']['ctrl_A']:.3f}/{row['nb100']['ctrl_A']:.3f} "
            f"G {row['nb5']['G']:.4f}/{row['nb100']['G']:.4f} elapsed {time.time()-started:.1f}s",
            flush=True,
        )
    summary = {}
    for arm in ("nb5", "nb100"):
        summary[arm] = {}
        for key in ("ctrl_A", "ctrl_B", "ctrl", "ewc_A", "ewc_B", "ewc", "G",
                    "T_B", "val_ctrl_A"):
            summary[arm][key] = float(np.mean([r[arm][key] for r in rows]))
        summary[arm]["G_values"] = [float(r[arm]["G"]) for r in rows]
    paired = {
        "G_nb100_minus_nb5": [float(r["nb100"]["G"] - r["nb5"]["G"]) for r in rows],
        "ctrlA_nb100_minus_nb5": [float(r["nb100"]["ctrl_A"] - r["nb5"]["ctrl_A"]) for r in rows],
        "ctrlB_nb100_minus_nb5": [float(r["nb100"]["ctrl_B"] - r["nb5"]["ctrl_B"]) for r in rows],
        "T_B_nb5": [int(r["nb5"]["T_B"]) for r in rows],
        "T_B_nb100": [int(r["nb100"]["T_B"]) for r in rows],
        "all_crossed": all(r["nb5"]["crossed"] and r["nb100"]["crossed"] for r in rows),
    }
    out = {
        "config": {
            "seeds": SEEDS, "theta": THETA, "N_A": NA, "N_B": [5, 100],
            "lr": LR, "target_ctrlA_val": TARGET, "burn_in": BURN_IN,
            "max_steps": MAX_STEPS, "check_every": CHECK_EVERY,
            "ind_fisher": IND_FISHER, "H": HIDDEN,
        },
        "summary": summary, "paired": paired, "rows": rows,
        "elapsed_seconds": float(time.time() - started),
    }
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
