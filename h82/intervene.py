"""H82: A100 early-stopped to match A5's A_before; all EWC arms use ind200 Fisher."""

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
SEEDS = list(range(240, 260))
POOL = 100
TEST = 200
IND_FISHER = 200
HIDDEN = 32
NW = 100
CONDITIONS = {
    "A5": (5, 300),
    "early": (100, 12),
    "full": (100, 300),
}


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


def main():
    started = time.time()
    dirs_a = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    dirs_b_ = dirs_b()
    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
        rng_a = np.random.default_rng(seed)
        a_pool, a_test = make_pool(rng_a, dirs_a, POOL)
        rng_b = np.random.default_rng(600000 + seed)
        b_pool, b_test = make_pool(rng_b, dirs_b_, POOL)
        rng_f = np.random.default_rng(910000 + seed)
        f_pool, _ = make_pool(rng_f, dirs_a, IND_FISHER, 1)
        xa_test = a_test.reshape(-1, c.D)
        xb_test = b_test.reshape(-1, c.D)
        y_test = np.repeat(np.arange(c.C), TEST)
        yb = np.repeat(np.arange(c.C), POOL)
        yf = np.repeat(np.arange(c.C), IND_FISHER)
        xb_tr = b_pool.reshape(-1, c.D)
        xf = f_pool.reshape(-1, c.D)
        for name, (na, t_a) in CONDITIONS.items():
            if name == "A5":
                init_rng = np.random.default_rng(810000 + seed)
            else:
                # early and full are the same A initialization at different stopping times
                init_rng = np.random.default_rng(820000 + seed)
            xa_tr = take(a_pool, na)
            ya = np.repeat(np.arange(c.C), na)
            c.STEPS = t_a
            p = c.train(xa_tr, ya, c.init(init_rng, HIDDEN))
            c.STEPS = 300
            acc_a_before = c.acc(xa_test, y_test, p)
            snap = tuple(a.copy() for a in p)
            fish = c.fisher(xf, yf, p)
            row = {"seed": seed, "theta": THETA, "condition": name, "N_A": na, "T_A": t_a,
                   "accA_before": acc_a_before}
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
        print(f"seed {seed} done rows {len(rows)} elapsed {time.time()-started:.1f}s", flush=True)

    summary = {}
    for name in CONDITIONS:
        rr = [x for x in rows if x["condition"] == name]
        summary[name] = {
            "N_A": rr[0]["N_A"],
            "T_A": rr[0]["T_A"],
            "n": len(rr),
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
    for name in CONDITIONS:
        rr = [x for x in rows if x["condition"] == name]
        paired[f"gain_{name}"] = [float(x["gain"]) for x in rr]
        paired[f"abefore_{name}"] = [float(x["accA_before"]) for x in rr]
    paired["H82a_early_minus_full"] = [
        float(a - b) for a, b in zip(paired["gain_early"], paired["gain_full"])
    ]
    paired["H82b_early_minus_A5"] = [
        float(a - b) for a, b in zip(paired["gain_early"], paired["gain_A5"])
    ]
    paired["manip_abefore_early_minus_A5"] = [
        float(a - b) for a, b in zip(paired["abefore_early"], paired["abefore_A5"])
    ]
    out = {
        "config": {
            "seeds": SEEDS,
            "theta": THETA,
            "N_B": POOL,
            "test_per_class": TEST,
            "ind_fisher_per_class": IND_FISHER,
            "H": HIDDEN,
            "steps_B": 300,
            "EWC_lambda": c.LAM,
            "conditions": {k: {"N_A": v[0], "T_A": v[1]} for k, v in CONDITIONS.items()},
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
