"""H80: split H79's N into A-side and B-side training budgets at theta=60."""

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
SEEDS = list(range(200, 220))
N_VALUES = [5, 25, 100]
POOL_PER_CLASS = 100
TEST_PER_CLASS = 200
HIDDEN = 32


def dirs_b():
    theta = np.deg2rad(THETA)
    eye = np.eye(c.D)
    return [
        3.0 * (np.cos(theta) * eye[k] + np.sin(theta) * eye[(k + 1) % c.C])
        for k in range(c.C)
    ]


def make_pool(rng, dirs, n_per_class, n_test=TEST_PER_CLASS):
    train = np.stack([rng.normal(dirs[k], 1.0, (n_per_class, c.D)) for k in range(c.C)])
    test = np.stack([rng.normal(dirs[k], 1.0, (n_test, c.D)) for k in range(c.C)])
    return train, test


def take(pool, n):
    return pool[:, :n, :].reshape(-1, c.D)


def main():
    started = time.time()
    dirs_a = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    dirs_b_ = dirs_b()
    y_train = np.repeat(np.arange(c.C), POOL_PER_CLASS)
    y_test = np.repeat(np.arange(c.C), TEST_PER_CLASS)
    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
        rng_a = np.random.default_rng(seed)
        a_train, a_test = make_pool(rng_a, dirs_a, POOL_PER_CLASS)
        rng_b = np.random.default_rng(500000 + seed)
        b_train, b_test = make_pool(rng_b, dirs_b_, POOL_PER_CLASS)
        xa_test, xb_test = a_test.reshape(-1, c.D), b_test.reshape(-1, c.D)
        for na in N_VALUES:
            xa_tr = take(a_train, na)
            ytr = np.repeat(np.arange(c.C), na)
            p = c.train(xa_tr, ytr, c.init(np.random.default_rng(700000 + seed * 1000 + na), HIDDEN))
            acc_a_before = c.acc(xa_test, y_test, p)
            snap = tuple(a.copy() for a in p)
            fish = c.fisher(xa_tr, ytr, p)
            for nb in N_VALUES:
                xb_tr = take(b_train, nb)
                yb = np.repeat(np.arange(c.C), nb)
                row = {
                    "seed": seed,
                    "theta": THETA,
                    "N_A": na,
                    "N_B": nb,
                    "accA_before": acc_a_before,
                }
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
    for na in N_VALUES:
        for nb in N_VALUES:
            rr = [x for x in rows if x["N_A"] == na and x["N_B"] == nb]
            summary[f"{na}|{nb}"] = {
                "N_A": na,
                "N_B": nb,
                "n": len(rr),
                "mean_ctrl": float(np.mean([x["avg_ctrl"] for x in rr])),
                "mean_ewc": float(np.mean([x["avg_ewc"] for x in rr])),
                "mean_gain": float(np.mean([x["gain"] for x in rr])),
                "mean_accA_before": float(np.mean([x["accA_before"] for x in rr])),
                "mean_accA_ctrl": float(np.mean([x["accA_ctrl"] for x in rr])),
                "mean_accB_ctrl": float(np.mean([x["accB_ctrl"] for x in rr])),
                "mean_accA_ewc": float(np.mean([x["accA_ewc"] for x in rr])),
                "mean_accB_ewc": float(np.mean([x["accB_ewc"] for x in rr])),
                "gain_values": [float(x["gain"]) for x in rr],
            }
    paired = {}
    for na in N_VALUES:
        for nb in N_VALUES:
            rr = [x for x in rows if x["N_A"] == na and x["N_B"] == nb]
            paired[f"G_{na}_{nb}"] = [float(x["gain"]) for x in rr]
            paired[f"ctrlB_{na}_{nb}"] = [float(x["accB_ctrl"]) for x in rr]
            paired[f"Abefore_{na}_{nb}"] = [float(x["accA_before"]) for x in rr]
    paired["A_side_effect"] = [
        float(a - b)
        for a, b in zip(paired["G_100_100"], paired["G_5_100"])
    ]
    paired["B_side_effect"] = [
        float(a - b)
        for a, b in zip(paired["G_100_100"], paired["G_100_5"])
    ]
    paired["ctrlB_NB100_minus_NB5_at_NA100"] = [
        float(a - b)
        for a, b in zip(paired["ctrlB_100_100"], paired["ctrlB_100_5"])
    ]
    paired["Abefore_NA100_minus_NA5_at_NB100"] = [
        float(a - b)
        for a, b in zip(paired["Abefore_100_100"], paired["Abefore_5_100"])
    ]
    out = {
        "config": {
            "seeds": SEEDS,
            "theta": THETA,
            "N_A_values": N_VALUES,
            "N_B_values": N_VALUES,
            "H": HIDDEN,
            "steps": c.STEPS,
            "lr": c.LR,
            "EWC_lambda": c.LAM,
            "pool_per_class": POOL_PER_CLASS,
            "test_per_class": TEST_PER_CLASS,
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
