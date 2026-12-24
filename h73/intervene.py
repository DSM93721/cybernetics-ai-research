"""H73: does pointwise Bayesian label conflict kappa predict the avgAcc ceiling and EWC gain?

Pure numpy; reads H65/H66 results and recomputes only task-distribution quantities.
No model retraining and no access to test labels.
"""

import json
import pathlib

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
RESEARCH = HERE.parent
THETAS = [0.0, 30.0, 45.0, 60.0, 65.0, 70.0, 75.0, 80.0, 85.0, 90.0]
BATCHES = 4
N_PER_BATCH = 500_000
SEED0 = 730_000


def task_means(theta_deg):
    theta = np.deg2rad(theta_deg)
    eye = np.eye(5)
    a = 3.0 * eye
    b = np.stack(
        [3.0 * (np.cos(theta) * eye[k] + np.sin(theta) * eye[(k + 1) % 5])
         for k in range(5)]
    )
    return a, b


def batch_stats(means_a, means_b, theta_deg, index, batch):
    rng = np.random.default_rng(SEED0 + index * 100 + batch)
    means = np.vstack([means_a, means_b])
    component = rng.integers(0, 10, N_PER_BATCH)
    x = means[component] + rng.normal(size=(N_PER_BATCH, 5))

    dist_a = ((x[:, None, :] - means_a[None, :, :]) ** 2).sum(axis=2)
    dist_b = ((x[:, None, :] - means_b[None, :, :]) ** 2).sum(axis=2)
    log_a_un = -0.5 * dist_a
    log_b_un = -0.5 * dist_b

    log_a = log_a_un - log_a_un.max(axis=1, keepdims=True)
    p_a = np.exp(log_a)
    p_a /= p_a.sum(axis=1, keepdims=True)
    log_b = log_b_un - log_b_un.max(axis=1, keepdims=True)
    p_b = np.exp(log_b)
    p_b /= p_b.sum(axis=1, keepdims=True)

    overlap_x = np.minimum(p_a, p_b).sum(axis=1)
    conflict_x = 1.0 - overlap_x

    # Equal priors make the label posterior under P_mix proportional to
    # phi_A,k + phi_B,k. Normalizing jointly across labels gives Bayes accuracy.
    log_pair = np.logaddexp(log_a_un, log_b_un)
    log_pair -= log_pair.max(axis=1, keepdims=True)
    pair = np.exp(log_pair)
    r = pair / pair.sum(axis=1, keepdims=True)

    source_a = component < 5
    return {
        "kappa": float(conflict_x.mean()),
        "overlap": float(overlap_x.mean()),
        "U": float(r.max(axis=1).mean()),
        "kappa_on_A_inputs": float(conflict_x[source_a].mean()),
        "kappa_on_B_inputs": float(conflict_x[~source_a].mean()),
    }


def fit_predict_quadratic(x_train, y_train, x_test):
    design = np.column_stack([np.ones_like(x_train), x_train, x_train ** 2])
    beta = np.linalg.lstsq(design, y_train, rcond=None)[0]
    test_design = np.column_stack([np.ones_like(x_test), x_test, x_test ** 2])
    return float(test_design @ beta), beta


def loocv(x, y, degree=2):
    pred = np.empty_like(y)
    for i in range(len(y)):
        keep = np.arange(len(y)) != i
        design = np.column_stack([x[keep] ** p for p in range(degree + 1)])
        beta = np.linalg.lstsq(design, y[keep], rcond=None)[0]
        pred[i] = np.array([x[i] ** p for p in range(degree + 1)]) @ beta
    sse = float(np.sum((y - pred) ** 2))
    sst = float(np.sum((y - y.mean()) ** 2))
    design_full = np.column_stack([x ** p for p in range(degree + 1)])
    beta_full = np.linalg.lstsq(design_full, y, rcond=None)[0]
    return {
        "r2": 1.0 - sse / sst,
        "sse": sse,
        "sst": sst,
        "beta": [float(v) for v in beta_full],
        "predictions": [float(v) for v in pred],
    }


def rankdata(values):
    order = np.argsort(values, kind="mergesort")
    ranks = np.empty(len(values), dtype=float)
    ranks[order] = np.arange(1, len(values) + 1, dtype=float)
    return ranks


def spearman(x, y):
    rx = rankdata(np.asarray(x))
    ry = rankdata(np.asarray(y))
    return float(np.corrcoef(rx, ry)[0, 1])


def arm_means():
    rows_out = {}
    for name in ("h65", "h66"):
        data = json.loads((RESEARCH / name / "result.json").read_text(encoding="utf-8"))
        rows_out.update(data["rows"])
    by_angle = {}
    for theta in THETAS:
        rows = rows_out[f"{theta:g}"]
        by_angle[f"{theta:g}"] = {
            "n": len(rows),
            "ctrl": float(np.mean([r["avg_ctrl"] for r in rows])),
            "ewc": float(np.mean([r["avg_ewc"] for r in rows])),
            "reh": float(np.mean([r["avg_reh"] for r in rows])),
            "gain_ewc": float(np.mean([r["avg_ewc"] - r["avg_ctrl"] for r in rows])),
            "gain_reh": float(np.mean([r["avg_reh"] - r["avg_ctrl"] for r in rows])),
            "gain_ewc_within_seed": [
                float(r["avg_ewc"] - r["avg_ctrl"]) for r in rows
            ],
        }
    return by_angle


def summarize(vals):
    a = np.asarray(vals, dtype=float)
    return {
        "mean": float(a.mean()),
        "se": float(a.std(ddof=1) / np.sqrt(len(a))),
        "batch_values": [float(v) for v in a],
    }


def main():
    empirical = arm_means()
    by_angle = {}
    for index, theta in enumerate(THETAS):
        means_a, means_b = task_means(theta)
        batches = [
            batch_stats(means_a, means_b, theta, index, batch)
            for batch in range(BATCHES)
        ]
        summary = {
            key: summarize([b[key] for b in batches])
            for key in ("kappa", "overlap", "U", "kappa_on_A_inputs", "kappa_on_B_inputs")
        }
        summary.update(empirical[f"{theta:g}"])
        summary["headroom_u_minus_ctrl"] = (
            summary["U"]["mean"] - summary["ctrl"]
        )
        summary["ceiling_check"] = {
            arm: summary[arm] <= (
                summary["U"]["mean"] + 3.0 * summary["U"]["se"] + 0.01
            )
            for arm in ("ctrl", "ewc", "reh")
        }
        by_angle[f"{theta:g}"] = summary

    kappa = np.array([by_angle[f"{t:g}"]["kappa"]["mean"] for t in THETAS])
    U = np.array([by_angle[f"{t:g}"]["U"]["mean"] for t in THETAS])
    gain = np.array([by_angle[f"{t:g}"]["gain_ewc"] for t in THETAS])
    ctrl = np.array([by_angle[f"{t:g}"]["ctrl"] for t in THETAS])
    ewc = np.array([by_angle[f"{t:g}"]["ewc"] for t in THETAS])
    headroom = U - ctrl
    slack = U - ewc

    main_tests = {
        "H73a_ceiling": {
            "criterion": "LOOCV R2 >= 0.80 for quadratic in kappa",
            "fit": loocv(kappa, U, degree=2),
            "spearman_kappa_U": spearman(kappa, U),
        },
        "H73b_gain": {
            "criterion": "LOOCV R2 >= 0.50 for quadratic in kappa",
            "fit": loocv(kappa, gain, degree=2),
            "spearman_kappa_gain": spearman(kappa, gain),
        },
    }
    main_tests["H73a_ceiling"]["supported"] = main_tests["H73a_ceiling"]["fit"]["r2"] >= 0.80
    main_tests["H73b_gain"]["supported"] = main_tests["H73b_gain"]["fit"]["r2"] >= 0.50
    main_tests["H73_overall_supported"] = (
        main_tests["H73a_ceiling"]["supported"]
        and main_tests["H73b_gain"]["supported"]
    )

    diagnostics = {
        "gain_vs_headroom_loocv": loocv(headroom, gain, degree=1),
        "gain_vs_U_loocv": loocv(U, gain, degree=2),
        "gain_vs_kappa_linear_loocv": loocv(kappa, gain, degree=1),
        "U_vs_kappa_linear_loocv": loocv(kappa, U, degree=1),
        "spearman_headroom_gain": spearman(headroom, gain),
        "spearman_headroom_slack": spearman(headroom, slack),
        "spearman_U_gain": spearman(U, gain),
        "spearman_kappa_ewc": spearman(kappa, ewc),
        "spearman_kappa_slack": spearman(kappa, slack),
        "headroom": [float(v) for v in headroom],
        "ewc_slack": [float(v) for v in slack],
        "gain_over_headroom": [float(g / h) for g, h in zip(gain, headroom)],
    }
    sensitivity = {
        "spearman_kappaA_U": spearman(
            [by_angle[f"{t:g}"]["kappa_on_A_inputs"]["mean"] for t in THETAS], U
        ),
        "spearman_kappaB_U": spearman(
            [by_angle[f"{t:g}"]["kappa_on_B_inputs"]["mean"] for t in THETAS], U
        ),
        "spearman_kappaA_gain": spearman(
            [by_angle[f"{t:g}"]["kappa_on_A_inputs"]["mean"] for t in THETAS], gain
        ),
        "spearman_kappaB_gain": spearman(
            [by_angle[f"{t:g}"]["kappa_on_B_inputs"]["mean"] for t in THETAS], gain
        ),
    }
    out = {
        "config": {
            "thetas": THETAS,
            "batches_per_theta": BATCHES,
            "samples_per_batch": N_PER_BATCH,
            "seed0": SEED0,
            "information_dim": 5,
            "reference_input": "(P_A + P_B)/2, equal task and class priors",
        },
        "angle_means": by_angle,
        "vector_theta": [float(t) for t in THETAS],
        "vector_kappa": [float(v) for v in kappa],
        "vector_overlap": [float(1.0 - v) for v in kappa],
        "vector_U": [float(v) for v in U],
        "vector_ctrl": [float(v) for v in ctrl],
        "vector_ewc": [float(v) for v in ewc],
        "vector_gain_ewc": [float(v) for v in gain],
        "vector_headroom": [float(v) for v in headroom],
        "main_tests": main_tests,
        "diagnostics": diagnostics,
        "sensitivity": sensitivity,
    }
    (HERE / "result.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "table": [
                    {
                        "theta": t,
                        "kappa": float(kappa[i]),
                        "U": float(U[i]),
                        "ctrl": float(ctrl[i]),
                        "ewc_gain": float(gain[i]),
                        "headroom": float(headroom[i]),
                    }
                    for i, t in enumerate(THETAS)
                ],
                "main_tests": main_tests,
                "diagnostics": {
                    key: value for key, value in diagnostics.items() if key != "headroom"
                },
                "sensitivity": sensitivity,
            },
            indent=2,
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
