"""H79: fixed task/r/U, vary training-set size N per class."""

import json
import pathlib
import sys
import time

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(HERE))
import calibrate_capacity as c  # noqa: E402


SEEDS = list(range(100, 120))
N_PER_CLASS = [5, 10, 25, 100]
THETAS = [0.0, 45.0, 60.0, 90.0]
HIDDEN = 32
TEST_PER_CLASS = 200
POOL_PER_CLASS = 100
R_BY_THETA = {"0": 1.0, "45": 0.490, "60": 0.169, "90": 0.0}


def dirs_b(theta_deg):
    theta = np.deg2rad(theta_deg)
    eye = np.eye(c.D)
    return [
        3.0 * (np.cos(theta) * eye[k] + np.sin(theta) * eye[(k + 1) % c.C])
        for k in range(c.C)
    ]


def make_pool(rng, dirs, n_per_class, n_test=TEST_PER_CLASS):
    train = np.stack([rng.normal(dirs[k], 1.0, (n_per_class, c.D)) for k in range(c.C)])
    test = np.stack([rng.normal(dirs[k], 1.0, (n_test, c.D)) for k in range(c.C)])
    y_train = np.repeat(np.arange(c.C), n_per_class)
    y_test = np.repeat(np.arange(c.C), n_test)
    return train, y_train, test, y_test


def take(pool, y, n):
    return pool[:, :n, :].reshape(-1, c.D), y.reshape(c.C, -1)[:, :n].reshape(-1)


def main():
    started = time.time()
    h73 = json.loads((BASE / "h73" / "result.json").read_text(encoding="utf-8"))
    u_by_theta = {
        str(int(t)): u for t, u in zip(h73["vector_theta"], h73["vector_U"])
    }
    dirs_a = [3.0 * np.eye(c.D)[k] for k in range(c.C)]
    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
        rng_a = np.random.default_rng(seed)
        a_train, ya, a_test, ya_test = make_pool(rng_a, dirs_a, POOL_PER_CLASS)
        b_data = {}
        for ti, theta in enumerate(THETAS):
            rng_b = np.random.default_rng(seed * 100 + ti)
            b_data[theta] = make_pool(rng_b, dirs_b(theta), POOL_PER_CLASS)
        for n in N_PER_CLASS:
            xa_tr, ytr = take(a_train, ya, n)
            p = c.train(xa_tr, ytr, c.init(np.random.default_rng(700000 + seed * 1000 + n), HIDDEN))
            acc_a_before = c.acc(a_test.reshape(-1, c.D), ya_test, p)
            snap = tuple(a.copy() for a in p)
            fish = c.fisher(xa_tr, ytr, p)
            for theta in THETAS:
                b_train, yb_pool, b_test, yb_test = b_data[theta]
                xb_tr, yb_tr = take(b_train, yb_pool, n)
                row = {
                    "seed": seed,
                    "N": n,
                    "theta": theta,
                    "r": R_BY_THETA[str(int(theta))],
                    "U": u_by_theta[str(int(theta))],
                    "accA_before": acc_a_before,
                }
                for mode in ("ctrl", "ewc"):
                    out = c.train(xb_tr, yb_tr, p, mode=mode, snap=snap, fish=fish)
                    aa = c.acc(a_test.reshape(-1, c.D), ya_test, out)
                    ab = c.acc(b_test.reshape(-1, c.D), yb_test, out)
                    row[f"accA_{mode}"] = aa
                    row[f"accB_{mode}"] = ab
                    row[f"avg_{mode}"] = (aa + ab) / 2.0
                row["gain"] = row["avg_ewc"] - row["avg_ctrl"]
                row["control_error"] = 1.0 - row["avg_ctrl"]
                row["headroom_U_minus_C"] = row["U"] - row["avg_ctrl"]
                rows.append(row)
        checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
        print(f"seed {seed} done rows {len(rows)} elapsed {time.time()-started:.1f}s", flush=True)

    summary = {}
    for theta in THETAS:
        for n in N_PER_CLASS:
            rr = [x for x in rows if x["theta"] == theta and x["N"] == n]
            summary[f"{theta:g}|{n}"] = {
                "theta": theta,
                "N": n,
                "r": R_BY_THETA[str(int(theta))],
                "U": u_by_theta[str(int(theta))],
                "n": len(rr),
                "mean_ctrl": float(np.mean([x["avg_ctrl"] for x in rr])),
                "mean_ewc": float(np.mean([x["avg_ewc"] for x in rr])),
                "mean_gain": float(np.mean([x["gain"] for x in rr])),
                "mean_accA_ctrl": float(np.mean([x["accA_ctrl"] for x in rr])),
                "mean_accB_ctrl": float(np.mean([x["accB_ctrl"] for x in rr])),
                "mean_accA_ewc": float(np.mean([x["accA_ewc"] for x in rr])),
                "mean_accB_ewc": float(np.mean([x["accB_ewc"] for x in rr])),
                "mean_headroom": float(np.mean([x["headroom_U_minus_C"] for x in rr])),
                "gain_values": [float(x["gain"]) for x in rr],
            }
    paired = {}
    for theta in THETAS:
        rr = [x for x in rows if x["theta"] == theta]
        for n in N_PER_CLASS:
            paired[f"gain_theta{theta:g}_N{n}"] = [
                float(x["gain"]) for x in rr if x["N"] == n
            ]
            paired[f"ctrl_theta{theta:g}_N{n}"] = [
                float(x["avg_ctrl"]) for x in rr if x["N"] == n
            ]
    paired["gain60_N100_minus_N5"] = [
        float(a - b)
        for a, b in zip(paired["gain_theta60_N100"], paired["gain_theta60_N5"])
    ]
    paired["ctrl60_N5_minus_N100"] = [
        float(a - b)
        for a, b in zip(paired["ctrl_theta60_N5"], paired["ctrl_theta60_N100"])
    ]
    paired["headroom60_N100_minus_N5"] = [
        float((u_by_theta["60"] - c100) - (u_by_theta["60"] - c5))
        for c5, c100 in zip(paired["ctrl_theta60_N5"], paired["ctrl_theta60_N100"])
    ]
    out = {
        "config": {
            "seeds": SEEDS,
            "N_per_class": N_PER_CLASS,
            "thetas": THETAS,
            "hidden": HIDDEN,
            "steps": c.STEPS,
            "lr": c.LR,
            "EWC_lambda": c.LAM,
            "test_per_class": TEST_PER_CLASS,
            "train_pool_per_class": POOL_PER_CLASS,
            "design": "nested training subsets, common test distribution; A cached per (seed,N)",
            "r_source": "H77 label agreement",
            "U_source": "H73 Bayes upper bound",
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
