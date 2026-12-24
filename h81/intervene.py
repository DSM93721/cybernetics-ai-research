"""H81: at theta=60, N_B=100, split A-side into training sample vs Fisher source."""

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
SEEDS = list(range(220, 240))
NA_VALUES = [5, 100]
POOL_PER_CLASS = 100
TEST_PER_CLASS = 200
IND_FISHER = [5, 25, 100, 200]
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
        rng_ind = np.random.default_rng(900000 + seed)
        ind_pool, _ = make_pool(rng_ind, dirs_a, max(IND_FISHER), 1)
        assert ind_pool.shape == (c.C, max(IND_FISHER), c.D)
        xa_test, xb_test = a_test.reshape(-1, c.D), b_test.reshape(-1, c.D)
        xb_tr = b_train.reshape(-1, c.D)
        for na in NA_VALUES:
            xa_tr = take(a_train, na)
            ytr_a = np.repeat(np.arange(c.C), na)
            p = c.train(xa_tr, ytr_a, c.init(np.random.default_rng(700000 + seed * 1000 + na), HIDDEN))
            acc_a_before = c.acc(xa_test, y_test, p)
            snap = tuple(a.copy() for a in p)
            # control once, common to all Fisher sources
            out = c.train(xb_tr, y_train, p, mode="ctrl")
            aa = c.acc(xa_test, y_test, out)
            ab = c.acc(xb_test, y_test, out)
            ctrl = {"accA": aa, "accB": ab, "avg": (aa + ab) / 2.0}
            row = {
                "seed": seed,
                "theta": THETA,
                "N_A": na,
                "N_B": POOL_PER_CLASS,
                "accA_before": acc_a_before,
                "ctrl": ctrl,
            }

            def run_fisher(source, xf, yf):
                fish = c.fisher(xf, yf, p)
                out2 = c.train(xb_tr, y_train, p, mode="ewc", snap=snap, fish=fish)
                aa2 = c.acc(xa_test, y_test, out2)
                ab2 = c.acc(xb_test, y_test, out2)
                avg2 = (aa2 + ab2) / 2.0
                row[f"accA_{source}"] = aa2
                row[f"accB_{source}"] = ab2
                row[f"avg_{source}"] = avg2
                row[f"gain_{source}"] = avg2 - ctrl["avg"]

            run_fisher("self", xa_tr, ytr_a)
            for m in IND_FISHER:
                run_fisher(f"ind{m}", take(ind_pool, m), np.repeat(np.arange(c.C), m))
            rows.append(row)
        checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
        print(f"seed {seed} done rows {len(rows)} elapsed {time.time()-started:.1f}s", flush=True)

    sources = ["self"] + [f"ind{m}" for m in IND_FISHER]
    summary = {}
    for na in NA_VALUES:
        rr = [x for x in rows if x["N_A"] == na]
        summary[f"N_A{na}"] = {
            "n": len(rr),
            "mean_accA_before": float(np.mean([x["accA_before"] for x in rr])),
            "mean_ctrl": float(np.mean([x["ctrl"]["avg"] for x in rr])),
            "mean_ctrl_accA": float(np.mean([x["ctrl"]["accA"] for x in rr])),
            "mean_ctrl_accB": float(np.mean([x["ctrl"]["accB"] for x in rr])),
            "sources": {},
        }
        for src in sources:
            summary[f"N_A{na}"]["sources"][src] = {
                "mean_gain": float(np.mean([x[f"gain_{src}"] for x in rr])),
                "mean_accA": float(np.mean([x[f"accA_{src}"] for x in rr])),
                "mean_accB": float(np.mean([x[f"accB_{src}"] for x in rr])),
                "gain_values": [float(x[f"gain_{src}"]) for x in rr],
            }
    paired = {}
    for na in NA_VALUES:
        rr = [x for x in rows if x["N_A"] == na]
        for src in sources:
            paired[f"G_NA{na}_{src}"] = [float(x[f"gain_{src}"]) for x in rr]
    paired["H81a_ind200_minus_self_at_NA5"] = [
        float(a - b)
        for a, b in zip(paired["G_NA5_ind200"], paired["G_NA5_self"])
    ]
    paired["H81b_NA100_minus_NA5_at_ind200"] = [
        float(a - b)
        for a, b in zip(paired["G_NA100_ind200"], paired["G_NA5_ind200"])
    ]
    out = {
        "config": {
            "seeds": SEEDS,
            "theta": THETA,
            "N_A": NA_VALUES,
            "N_B": POOL_PER_CLASS,
            "fisher_sources": sources,
            "independent_fisher_sizes": IND_FISHER,
            "H": HIDDEN,
            "steps": c.STEPS,
            "lr": c.LR,
            "EWC_lambda": c.LAM,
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
