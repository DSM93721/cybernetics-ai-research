"""H83: validation-matched early stopping for A100 vs A5, all using ind200 Fisher."""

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
SEEDS = list(range(260, 280))
POOL = 100
TEST = 200
VAL = 500
IND_FISHER = 200
HIDDEN = 32


def dirs_b():
    theta = np.deg2rad(THETA)
    eye = np.eye(c.D)
    return [
        3.0 * (np.cos(theta) * eye[k] + np.sin(theta) * eye[(k + 1) % c.C])
        for k in range(c.C)
    ]


def make_pool(rng, dirs, n_per_class, n_test=TEST):
    train = np.stack([rng.normal(dirs[k], 1.0, (n_per_class, c.D)) for k in range(c.C)])
    test = np.stack([rng.normal(dirs[k], 1.0, (n_test, c.D)) for k in range(c.C)])
    return train, test


def take(pool, n):
    return pool[:, :n, :].reshape(-1, c.D)


def train_until_val(x, y, p0, xval, yval, target, max_steps=300):
    w1, b1, w2, b2 = [a.copy() for a in p0]
    yh = c.onehot(y)
    n = len(x)
    seen = 0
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
        seen = step
        if c.acc(xval, yval, (w1, b1, w2, b2)) >= target:
            break
    return (w1, b1, w2, b2), seen, c.acc(xval, yval, (w1, b1, w2, b2))


def main():
    started = time.time()
    dirs_a = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    dirs_b_ = dirs_b()
    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
        rng_a = np.random.default_rng(seed)
        a_pool, a_test = make_pool(rng_a, dirs_a, POOL)
        rng_v = np.random.default_rng(400000 + seed)
        a_val, _ = make_pool(rng_v, dirs_a, VAL, 1)
        rng_b = np.random.default_rng(600000 + seed)
        b_pool, b_test = make_pool(rng_b, dirs_b_, POOL)
        rng_f = np.random.default_rng(920000 + seed)
        f_pool, _ = make_pool(rng_f, dirs_a, IND_FISHER, 1)
        xa_test, xa_val = a_test.reshape(-1, c.D), a_val.reshape(-1, c.D)
        xb_test = b_test.reshape(-1, c.D)
        xf = f_pool.reshape(-1, c.D)
        y_test = np.repeat(np.arange(c.C), TEST)
        y_val = np.repeat(np.arange(c.C), VAL)
        yf = np.repeat(np.arange(c.C), IND_FISHER)
        yb = np.repeat(np.arange(c.C), POOL)
        xb_tr = b_pool.reshape(-1, c.D)

        c.STEPS = 300
        p5 = c.train(take(a_pool, 5), np.repeat(np.arange(c.C), 5),
                     c.init(np.random.default_rng(710000 + seed), HIDDEN))
        a5_before = c.acc(xa_test, y_test, p5)
        target = c.acc(xa_val, y_val, p5)
        p100_init = c.init(np.random.default_rng(720000 + seed), HIDDEN)
        p_early, stop_step, early_val = train_until_val(
            take(a_pool, 100), np.repeat(np.arange(c.C), 100),
            p100_init, xa_val, y_val, target
        )
        p_full = c.train(take(a_pool, 100), np.repeat(np.arange(c.C), 100), p100_init)
        cond_params = {
            "A5": (5, 300, p5, a5_before),
            "early": (100, stop_step, p_early, c.acc(xa_test, y_test, p_early)),
            "full": (100, 300, p_full, c.acc(xa_test, y_test, p_full)),
        }
        for name, (na, ta, p, a_before) in cond_params.items():
            snap = tuple(a.copy() for a in p)
            fish = c.fisher(xf, yf, p)
            row = {"seed": seed, "theta": THETA, "condition": name, "N_A": na,
                   "T_A": ta, "val_target": target, "early_val": early_val,
                   "accA_before": a_before}
            for mode in ("ctrl", "ewc"):
                out = c.train(xb_tr, yb, p, mode=mode, snap=snap, fish=fish)
                aa = c.acc(xa_test, y_test, out)
                ab = c.acc(xb_test, y_test, out)
                row[f"accA_{mode}"] = aa
                row[f"accB_{mode}"] = ab
                row[f"avg_{mode}"] = (aa + ab) / 2.0
            row["gain"] = row["avg_ewc"] - row["avg_ctrl"]
            rows.append(row)
        checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
        print(f"seed {seed} target {target:.3f} stop {stop_step} rows {len(rows)} elapsed {time.time()-started:.1f}s", flush=True)

    summary = {}
    for name in ("A5", "early", "full"):
        rr = [x for x in rows if x["condition"] == name]
        summary[name] = {
            "n": len(rr),
            "mean_stop_step": float(np.mean([x["T_A"] for x in rr])),
            "mean_accA_before": float(np.mean([x["accA_before"] for x in rr])),
            "mean_ctrl": float(np.mean([x["avg_ctrl"] for x in rr])),
            "mean_ewc": float(np.mean([x["avg_ewc"] for x in rr])),
            "mean_gain": float(np.mean([x["gain"] for x in rr])),
            "mean_accA_ctrl": float(np.mean([x["accA_ctrl"] for x in rr])),
            "mean_accB_ctrl": float(np.mean([x["accB_ctrl"] for x in rr])),
            "mean_accA_ewc": float(np.mean([x["accA_ewc"] for x in rr])),
            "mean_accB_ewc": float(np.mean([x["accB_ewc"] for x in rr])),
            "gain_values": [float(x["gain"]) for x in rr],
            "abefore_values": [float(x["accA_before"]) for x in rr],
        }
    paired = {}
    for name in ("A5", "early", "full"):
        rr = [x for x in rows if x["condition"] == name]
        paired[f"gain_{name}"] = [float(x["gain"]) for x in rr]
        paired[f"abefore_{name}"] = [float(x["accA_before"]) for x in rr]
        paired[f"stop_{name}"] = [int(x["T_A"]) for x in rr]
    paired["H83a_early_minus_full"] = [
        float(a - b) for a, b in zip(paired["gain_early"], paired["gain_full"])
    ]
    paired["H83b_early_minus_A5"] = [
        float(a - b) for a, b in zip(paired["gain_early"], paired["gain_A5"])
    ]
    paired["manip_abefore_early_minus_A5"] = [
        float(a - b) for a, b in zip(paired["abefore_early"], paired["abefore_A5"])
    ]
    paired["manip_abefore_full_minus_A5"] = [
        float(a - b) for a, b in zip(paired["abefore_full"], paired["abefore_A5"])
    ]
    out = {
        "config": {
            "seeds": SEEDS,
            "theta": THETA,
            "N_B": POOL,
            "test_per_class": TEST,
            "val_per_class": VAL,
            "ind_fisher_per_class": IND_FISHER,
            "H": HIDDEN,
            "steps_B": 300,
            "EWC_lambda": c.LAM,
            "r": 0.169,
            "U": 0.7436,
        },
        "summary": summary,
        "paired": paired,
        "rows": rows,
        "elapsed_seconds": float(time.time() - started),
    }
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
