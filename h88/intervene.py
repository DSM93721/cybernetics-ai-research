"""H88: match control accuracy on A (not total avg) after a burn-in."""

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
SEEDS = list(range(460, 480))
MATCH_LR = 0.01
BURN_IN = 100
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


def train_ctrl_until_val(x, y, p0, xa_val, yval, target, max_steps=2000, check_every=5):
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
                return (w1, b1, w2, b2), step, va
    va = c.acc(xa_val, yval, (w1, b1, w2, b2))
    return (w1, b1, w2, b2), max_steps, va


def main():
    started = time.time()
    da = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    db = dirs_b()
    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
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
        xa_val, xb_val = av.reshape(-1, c.D), bv.reshape(-1, c.D)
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

        c.STEPS = 600
        c.LR = 0.1
        ref_ctrl = c.train(xb5, yb5, p, mode="ctrl")
        ref_ewc = c.train(xb5, yb5, p, mode="ewc", snap=snap, fish=fish)
        target_val = c.acc(xa_val, y_val, ref_ctrl)
        ref_c = 0.5 * (c.acc(xa_test, y_test, ref_ctrl) + c.acc(xb_test, y_test, ref_ctrl))
        ref_e = 0.5 * (c.acc(xa_test, y_test, ref_ewc) + c.acc(xb_test, y_test, ref_ewc))
        ref_ctrl_a = c.acc(xa_test, y_test, ref_ctrl)
        ref_ctrl_b = c.acc(xb_test, y_test, ref_ctrl)
        ref_ewc_a = c.acc(xa_test, y_test, ref_ewc)
        ref_ewc_b = c.acc(xb_test, y_test, ref_ewc)
        row = {
            "seed": seed, "theta": THETA, "accA_before": abefore,
            "ref": {"N_B": 5, "T_B": 600, "ctrl": ref_c, "ewc": ref_e, "G": ref_e - ref_c,
                    "target_val": target_val, "ctrl_A": ref_ctrl_a, "ctrl_B": ref_ctrl_b,
                    "ewc_A": ref_ewc_a, "ewc_B": ref_ewc_b},
        }
        c.LR = MATCH_LR
        match_ctrl, stop, match_val = train_ctrl_until_val(
            xb100, yb100, p, xa_val, y_val, target_val
        )
        c.STEPS = stop
        match_ewc = c.train(xb100, yb100, p, mode="ewc", snap=snap, fish=fish)
        m_c = 0.5 * (c.acc(xa_test, y_test, match_ctrl) + c.acc(xb_test, y_test, match_ctrl))
        m_e = 0.5 * (c.acc(xa_test, y_test, match_ewc) + c.acc(xb_test, y_test, match_ewc))
        m_ca = c.acc(xa_test, y_test, match_ctrl)
        m_cb = c.acc(xb_test, y_test, match_ctrl)
        m_ea = c.acc(xa_test, y_test, match_ewc)
        m_eb = c.acc(xb_test, y_test, match_ewc)
        row["match"] = {
            "N_B": 100, "T_B": stop, "ctrl": m_c, "ewc": m_e, "G": m_e - m_c,
            "val_ctrl_A": match_val, "ctrl_A": m_ca, "ctrl_B": m_cb,
            "ewc_A": m_ea, "ewc_B": m_eb,
        }
        rows.append(row)
        checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
        print(f"seed {seed} stop {stop} refC {ref_c:.3f} matchC {m_c:.3f} G {row['ref']['G']:.4f} {row['match']['G']:.4f} elapsed {time.time()-started:.1f}s", flush=True)
        c.STEPS = 300
        c.LR = 0.1

    summary = {}
    for arm in ("ref", "match"):
        summary[arm] = {
            "mean_ctrl": float(np.mean([r[arm]["ctrl"] for r in rows])),
            "mean_ewc": float(np.mean([r[arm]["ewc"] for r in rows])),
            "mean_G": float(np.mean([r[arm]["G"] for r in rows])),
            "mean_ctrl_A": float(np.mean([r[arm]["ctrl_A"] for r in rows])),
            "mean_ctrl_B": float(np.mean([r[arm]["ctrl_B"] for r in rows])),
            "mean_ewc_A": float(np.mean([r[arm]["ewc_A"] for r in rows])),
            "mean_ewc_B": float(np.mean([r[arm]["ewc_B"] for r in rows])),
            "G_values": [float(r[arm]["G"]) for r in rows],
        }
    summary["match"]["mean_T_B"] = float(np.mean([r["match"]["T_B"] for r in rows]))
    summary["ref"]["mean_target_val"] = float(np.mean([r["ref"]["target_val"] for r in rows]))
    paired = {
        "G_match_minus_ref": [float(r["match"]["G"] - r["ref"]["G"]) for r in rows],
        "C_match_minus_ref": [float(r["match"]["ctrl"] - r["ref"]["ctrl"]) for r in rows],
        "ctrlA_match_minus_ref": [float(r["match"]["ctrl_A"] - r["ref"]["ctrl_A"]) for r in rows],
        "ctrlB_match_minus_ref": [float(r["match"]["ctrl_B"] - r["ref"]["ctrl_B"]) for r in rows],
        "T_B_star": [int(r["match"]["T_B"]) for r in rows],
    }
    out = {
        "config": {"seeds": SEEDS, "theta": THETA, "N_A": NA, "N_B_ref": 5, "N_B_match": 100,
                   "T_ref": 600, "match_lr": MATCH_LR, "match_burn_in": BURN_IN,
                   "match_max_steps": 2000,
                   "check_every": 5, "ind_fisher": IND_FISHER, "H": HIDDEN,
                   "r": 0.169, "U": 0.7436},
        "summary": summary, "paired": paired, "rows": rows,
        "elapsed_seconds": float(time.time() - started),
    }
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
