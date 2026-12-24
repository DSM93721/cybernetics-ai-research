"""Calibration only: scan B training steps for NA=100, NB=5/100, ind200 Fisher."""

import json
import pathlib
import sys

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE / "h79"))
import calibrate_capacity as c  # noqa: E402


THETA = 60.0
SEEDS = [0, 1, 2]
STEPS_GRID = [50, 100, 150, 300, 600]
NB_GRID = [5, 100]
NA = 100
POOL = 100
TEST = 200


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
    da = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    db = dirs_b()
    rows = []
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        ap, at = make_pool(rng, da, POOL)
        rngb = np.random.default_rng(500000 + seed)
        bp, bt = make_pool(rngb, db, POOL)
        xa_tr = take(ap, NA)
        xb_test = bt.reshape(-1, c.D)
        xa_test = at.reshape(-1, c.D)
        yT = np.repeat(np.arange(c.C), TEST)
        ya = np.repeat(np.arange(c.C), NA)
        c.STEPS = 300
        p = c.train(xa_tr, ya, c.init(np.random.default_rng(700000 + seed * 1000 + NA), 32))
        rngf = np.random.default_rng(920000 + seed)
        fp, _ = make_pool(rngf, da, 200, 1)
        fish = c.fisher(fp.reshape(-1, c.D), np.repeat(np.arange(c.C), 200), p)
        snap = tuple(a.copy() for a in p)
        for nb in NB_GRID:
            xb_tr = take(bp, nb)
            yb = np.repeat(np.arange(c.C), nb)
            for st in STEPS_GRID:
                c.STEPS = st
                row = {"seed": seed, "N_B": nb, "T_B": st}
                outs = {}
                for mode in ("ctrl", "ewc"):
                    out = c.train(xb_tr, yb, p, mode=mode, snap=snap, fish=fish)
                    aa = c.acc(xa_test, yT, out)
                    ab = c.acc(xb_test, yT, out)
                    row[f"avg_{mode}"] = (aa + ab) / 2.0
                    row[f"accA_{mode}"] = aa
                    row[f"accB_{mode}"] = ab
                row["gain"] = row["avg_ewc"] - row["avg_ctrl"]
                rows.append(row)
                print(row, flush=True)
        c.STEPS = 300
    (HERE / "calibration_steps.json").write_text(
        json.dumps({"purpose": "calibration only; uses independent 200/class A Fisher", "rows": rows}, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
