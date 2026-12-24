"""H75: same one context bit, different placements (add / gate / select)."""

import json
import pathlib
import sys

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
RESEARCH = HERE.parent
sys.path.insert(0, str(RESEARCH))
import h74.intervene as base  # noqa: E402


D = base.D
H = base.H
C = base.C
LR = base.LR
STEPS = base.STEPS
SEEDS = base.SEEDS
EWC_LAM = base.EWC_LAM
DIRS_A = base.DIRS_A
DIRS_B = base.DIRS_B


def sigmoid(z):
    out = np.empty_like(z)
    pos = z >= 0
    out[pos] = 1.0 / (1.0 + np.exp(-z[pos]))
    ez = np.exp(z[~pos])
    out[~pos] = ez / (1.0 + ez)
    return out


def fwd_gate(x, s, w1, b1, g, w2, b2):
    z1 = x @ w1 + b1
    r = np.maximum(z1, 0.0)
    q = sigmoid(s * g)
    a1 = r * q
    z2 = a1 @ w2 + b2
    z2 -= z2.max(axis=1, keepdims=True)
    p = np.exp(z2)
    p /= p.sum(axis=1, keepdims=True)
    return r, z1, q, p


def acc_gate(x, y, s, w1, b1, g, w2, b2):
    _, _, _, p = fwd_gate(x, s, w1, b1, g, w2, b2)
    return float((p.argmax(axis=1) == y).mean())


def fisher_gate(x, y, s, w1, b1, g, w2, b2):
    r, z1, q, p = fwd_gate(x, s, w1, b1, g, w2, b2)
    dz2 = p - base.onehot(y)
    f_w2 = ((r[:, :, None] * q[None, :, None] * dz2[:, None, :]) ** 2).mean(axis=0)
    f_b2 = (dz2 ** 2).mean(axis=0)
    da1 = dz2 @ w2.T
    dg_samples = (da1 * r * (s * q * (1.0 - q))).sum(axis=1)
    f_g = (dg_samples ** 2).mean(axis=0)
    dz1 = da1 * q * (z1 > 0)
    f_w1 = ((x[:, :, None] * dz1[:, None, :]) ** 2).mean(axis=0)
    f_b1 = (dz1 ** 2).mean(axis=0)
    return tuple(_normalize(f) for f in (f_w1, f_b1, f_g, f_w2, f_b2))


def _normalize(f):
    m = f.mean()
    return f / m if m > 0 else f


def _damped(lam, fisher):
    return (lam * fisher) / (1.0 + lam * fisher)


def train_gate(x, y, s, w1, b1, g, w2, b2, mode="ctrl", snap=None, fish=None, lam=1.0):
    n = x.shape[0]
    target = base.onehot(y)
    for _ in range(STEPS):
        r, z1, q, p = fwd_gate(x, s, w1, b1, g, w2, b2)
        dz2 = (p - target) / n
        gw2 = (r * q).T @ dz2
        gb2 = dz2.sum(axis=0)
        da1 = dz2 @ w2.T
        gg = (da1 * r * (s * q * (1.0 - q))).sum(axis=0)
        dz1 = da1 * q * (z1 > 0)
        gw1 = x.T @ dz1
        gb1 = dz1.sum(axis=0)
        if mode == "ewc":
            w1a, b1a, ga, w2a, b2a = snap
            fw1, fb1, fg, fw2, fb2 = fish
            gw1 += _damped(lam, fw1) * (w1 - w1a)
            gb1 += _damped(lam, fb1) * (b1 - b1a)
            gg += _damped(lam, fg) * (g - ga)
            gw2 += _damped(lam, fw2) * (w2 - w2a)
            gb2 += _damped(lam, fb2) * (b2 - b2a)
        w2 = w2 - LR * gw2
        b2 = b2 - LR * gb2
        w1 = w1 - LR * gw1
        b1 = b1 - LR * gb1
        g = g - LR * gg
    return w1, b1, g, w2, b2


def _tv(p_minus, p_plus):
    return float(0.5 * np.abs(p_plus - p_minus).sum(axis=1).mean())


def run_seed(seed):
    row = {"seed": seed}

    # none
    rng = np.random.default_rng(seed)
    xa, ya, xat, yat = base.make_task(rng, DIRS_A)
    xb, yb, xbt, ybt = base.make_task(rng, DIRS_B)
    xmix = np.vstack([xat, xbt])
    w1, b1, w2, b2 = base.init_single(rng)
    w1, b1, w2, b2 = base.train_std(xa, ya, w1, b1, w2, b2)
    row["accA_before_none"] = base.acc_std(xat, yat, w1, b1, w2, b2)
    snap = (w1.copy(), b1.copy(), w2.copy(), b2.copy())
    fish = base.fisher_std(xa, ya, w1, b1, w2, b2)
    for mode in ("ctrl", "ewc"):
        out = base.train_std(xb, yb, w1.copy(), b1.copy(), w2.copy(), b2.copy(),
                             mode=mode, snap=snap, fish=fish, lam=EWC_LAM)
        aa = base.acc_std(xat, yat, *out)
        ab = base.acc_std(xbt, ybt, *out)
        row[f"accA_none_{mode}"] = aa
        row[f"accB_none_{mode}"] = ab
        row[f"avg_none_{mode}"] = (aa + ab) / 2.0
        row[f"lever_none_{mode}"] = 0.0

    # add: scalar context added before ReLU
    rng = np.random.default_rng(seed)
    xa, ya, xat, yat = base.make_task(rng, DIRS_A)
    xb, yb, xbt, ybt = base.make_task(rng, DIRS_B)
    xmix = np.vstack([xat, xbt])
    w1, b1, w2, b2 = base.init_single(rng)
    c = rng.normal(0, 0.3, H)
    w1, b1, c, w2, b2 = base.train_bit(xa, ya, -1.0, w1, b1, c, w2, b2)
    row["accA_before_add"] = base.acc_bit(xat, yat, -1.0, w1, b1, c, w2, b2)
    snap = (w1.copy(), b1.copy(), w2.copy(), b2.copy(), c.copy())
    fish = base.fisher_bit(xa, ya, -1.0, w1, b1, c, w2, b2)
    for mode in ("ctrl", "ewc"):
        out = base.train_bit(xb, yb, 1.0, w1.copy(), b1.copy(), c.copy(), w2.copy(), b2.copy(),
                             mode=mode, snap=snap, fish=fish, lam=EWC_LAM)
        aa = base.acc_bit(xat, yat, -1.0, *out)
        ab = base.acc_bit(xbt, ybt, 1.0, *out)
        aa_w = base.acc_bit(xat, yat, 1.0, *out)
        ab_w = base.acc_bit(xbt, ybt, -1.0, *out)
        p_minus = base.fwd_bit(xmix, -1.0, *out)[2]
        p_plus = base.fwd_bit(xmix, 1.0, *out)[2]
        row[f"accA_add_{mode}"] = aa
        row[f"accB_add_{mode}"] = ab
        row[f"avg_add_{mode}"] = (aa + ab) / 2.0
        row[f"wrong_avg_add_{mode}"] = (aa_w + ab_w) / 2.0
        row[f"lever_add_{mode}"] = _tv(p_minus, p_plus)

    # gate: scalar context multiplies each hidden ReLU output
    rng = np.random.default_rng(seed)
    xa, ya, xat, yat = base.make_task(rng, DIRS_A)
    xb, yb, xbt, ybt = base.make_task(rng, DIRS_B)
    xmix = np.vstack([xat, xbt])
    w1, b1, w2, b2 = base.init_single(rng)
    g = rng.normal(0, 0.3, H)
    w1, b1, g, w2, b2 = train_gate(xa, ya, -1.0, w1, b1, g, w2, b2)
    row["accA_before_gate"] = acc_gate(xat, yat, -1.0, w1, b1, g, w2, b2)
    snap = (w1.copy(), b1.copy(), g.copy(), w2.copy(), b2.copy())
    fish = fisher_gate(xa, ya, -1.0, w1, b1, g, w2, b2)
    for mode in ("ctrl", "ewc"):
        out = train_gate(xb, yb, 1.0, w1.copy(), b1.copy(), g.copy(), w2.copy(), b2.copy(),
                         mode=mode, snap=snap, fish=fish, lam=EWC_LAM)
        aa = acc_gate(xat, yat, -1.0, *out)
        ab = acc_gate(xbt, ybt, 1.0, *out)
        aa_w = acc_gate(xat, yat, 1.0, *out)
        ab_w = acc_gate(xbt, ybt, -1.0, *out)
        p_minus = fwd_gate(xmix, -1.0, *out)[3]
        p_plus = fwd_gate(xmix, 1.0, *out)[3]
        row[f"accA_gate_{mode}"] = aa
        row[f"accB_gate_{mode}"] = ab
        row[f"avg_gate_{mode}"] = (aa + ab) / 2.0
        row[f"wrong_avg_gate_{mode}"] = (aa_w + ab_w) / 2.0
        row[f"lever_gate_{mode}"] = _tv(p_minus, p_plus)

    # select: the same bit chooses one of two readout heads
    rng = np.random.default_rng(seed)
    xa, ya, xat, yat = base.make_task(rng, DIRS_A)
    xb, yb, xbt, ybt = base.make_task(rng, DIRS_B)
    xmix = np.vstack([xat, xbt])
    w1, b1, w2a, b2a, w2b0, b2b0 = base.init_head(rng)
    w1, b1, w2a, b2a = base.train_head_a(xa, ya, w1, b1, w2a, b2a)
    row["accA_before_select"] = base.acc_std(xat, yat, w1, b1, w2a, b2a)
    snap = (w1.copy(), b1.copy())
    fish = base.fisher_head(xa, ya, w1, b1, w2a, b2a)
    for mode in ("ctrl", "ewc"):
        w1x, b1x, w2bx, b2bx = base.train_head_b(
            xb, yb, w1.copy(), b1.copy(), w2b0.copy(), b2b0.copy(),
            mode=mode, snap=snap, fish=fish, lam=EWC_LAM,
        )
        aa = base.acc_std(xat, yat, w1x, b1x, w2a, b2a)
        ab = base.acc_std(xbt, ybt, w1x, b1x, w2bx, b2bx)
        aa_w = base.acc_std(xat, yat, w1x, b1x, w2bx, b2bx)
        ab_w = base.acc_std(xbt, ybt, w1x, b1x, w2a, b2a)
        p_a = base.fwd_std(xmix, w1x, b1x, w2a, b2a)[2]
        p_b = base.fwd_std(xmix, w1x, b1x, w2bx, b2bx)[2]
        row[f"accA_select_{mode}"] = aa
        row[f"accB_select_{mode}"] = ab
        row[f"avg_select_{mode}"] = (aa + ab) / 2.0
        row[f"wrong_avg_select_{mode}"] = (aa_w + ab_w) / 2.0
        row[f"lever_select_{mode}"] = _tv(p_a, p_b)

    return row


def average_ranks(values):
    a = np.asarray(values, dtype=float)
    order = np.argsort(a, kind="mergesort")
    sorted_a = a[order]
    sorted_ranks = np.empty(len(a), dtype=float)
    i = 0
    while i < len(a):
        j = i + 1
        while j < len(a) and sorted_a[j] == sorted_a[i]:
            j += 1
        sorted_ranks[i:j] = (i + j - 1) / 2.0 + 1.0
        i = j
    ranks = np.empty(len(a), dtype=float)
    ranks[order] = sorted_ranks
    return ranks


def spearman(x, y):
    return float(np.corrcoef(average_ranks(x), average_ranks(y))[0, 1])


def main():
    rows = [run_seed(seed) for seed in range(SEEDS)]
    arms = ("none", "add", "gate", "select")
    contexts = {}
    for arm in arms:
        contexts[arm] = {}
        for mode in ("ctrl", "ewc"):
            aa = np.array([r[f"accA_{arm}_{mode}"] for r in rows])
            ab = np.array([r[f"accB_{arm}_{mode}"] for r in rows])
            av = np.array([r[f"avg_{arm}_{mode}"] for r in rows])
            lev = np.array([r[f"lever_{arm}_{mode}"] for r in rows])
            item = {
                "mean_avg": float(av.mean()),
                "mean_accA": float(aa.mean()),
                "mean_accB": float(ab.mean()),
                "mean_leverage": float(lev.mean()),
                "values": [float(v) for v in av],
                "leverage_values": [float(v) for v in lev],
            }
            if arm != "none":
                wr = np.array([r[f"wrong_avg_{arm}_{mode}"] for r in rows])
                item["mean_wrong_context_avg"] = float(wr.mean())
                item["correct_minus_wrong_values"] = [float(v) for v in av - wr]
                item["mean_correct_minus_wrong"] = float((av - wr).mean())
            contexts[arm][mode] = item
        contexts[arm]["gain_ewc"] = [
            float(r[f"avg_{arm}_ewc"] - r[f"avg_{arm}_ctrl"]) for r in rows
        ]
        contexts[arm]["mean_gain_ewc"] = float(np.mean(contexts[arm]["gain_ewc"]))
        contexts[arm]["mean_leverage_ewc"] = contexts[arm]["ewc"]["mean_leverage"]

    none_ctrl = np.array(contexts["none"]["ctrl"]["values"])
    gate_ctrl = np.array(contexts["gate"]["ctrl"]["values"])
    add_ctrl = np.array(contexts["add"]["ctrl"]["values"])
    select_ctrl = np.array(contexts["select"]["ctrl"]["values"])
    paired = {
        "context_gain_add": [float(v) for v in add_ctrl - none_ctrl],
        "context_gain_gate": [float(v) for v in gate_ctrl - none_ctrl],
        "context_gain_select": [float(v) for v in select_ctrl - none_ctrl],
        "gate_minus_add": [float(v) for v in gate_ctrl - add_ctrl],
        "select_minus_add": [float(v) for v in select_ctrl - add_ctrl],
    }
    for arm in arms:
        paired[f"ewc_gain_{arm}"] = contexts[arm]["gain_ewc"]
        if arm != "none":
            paired[f"correct_minus_wrong_{arm}_ctrl"] = contexts[arm]["ctrl"][
                "correct_minus_wrong_values"
            ]
            paired[f"correct_minus_wrong_{arm}_ewc"] = contexts[arm]["ewc"][
                "correct_minus_wrong_values"
            ]

    # n=120 ctrl runs: label-free leverage vs ctrl avgAcc.
    lev_all = np.hstack([
        np.array(contexts[arm]["ctrl"]["leverage_values"]) for arm in arms
    ])
    acc_all = np.hstack([
        np.array(contexts[arm]["ctrl"]["values"]) for arm in arms
    ])
    arm_levers = [contexts[arm]["ctrl"]["mean_leverage"] for arm in arms]
    arm_accs = [contexts[arm]["ctrl"]["mean_avg"] for arm in arms]
    rho_all = spearman(lev_all, acc_all)
    rho_arm = spearman(arm_levers, arm_accs)

    summary = {
        "seeds": SEEDS,
        "task": "theta=90 cyclic label permutation",
        "EWC_lambda": EWC_LAM,
        "contexts": contexts,
        "paired": paired,
        "leverage_prediction": {
            "definition": "mean TV between outputs under context bit -1 vs +1, test-input mix, labels unused",
            "spearman_all_ctrl_n120": rho_all,
            "spearman_arm_mean_ctrl_n4": rho_arm,
            "arm_ctrl_means": arm_accs,
            "arm_ctrl_leverages": arm_levers,
        },
        "decision_inputs": {
            "gate_ctrl_mean": contexts["gate"]["ctrl"]["mean_avg"],
            "add_ctrl_mean": contexts["add"]["ctrl"]["mean_avg"],
            "select_ctrl_mean": contexts["select"]["ctrl"]["mean_avg"],
            "none_ctrl_mean": contexts["none"]["ctrl"]["mean_avg"],
            "gate_minus_add_mean": float((gate_ctrl - add_ctrl).mean()),
            "gate_minus_add_pos": int((gate_ctrl - add_ctrl > 0).sum()),
            "gate_ewc_gain_mean": contexts["gate"]["mean_gain_ewc"],
            "select_ewc_gain_mean": contexts["select"]["mean_gain_ewc"],
            "add_ewc_gain_mean": contexts["add"]["mean_gain_ewc"],
            "none_ewc_gain_mean": contexts["none"]["mean_gain_ewc"],
        },
        "preregistered_thresholds": {
            "H75a": "Spearman(leverage, ctrl avgAcc) across n=120 >= 0.80",
            "H75b": "gate ctrl >=0.85; gate-add >=0.20 with paired one-sided p<0.05",
        },
        "checks": {
            "H75a_static": bool(rho_all >= 0.80),
            "H75b_static_inputs": bool(
                contexts["gate"]["ctrl"]["mean_avg"] >= 0.85
                and float((gate_ctrl - add_ctrl).mean()) >= 0.20
            ),
            "H74_reproduction": {
                "none_ctrl": contexts["none"]["ctrl"]["mean_avg"],
                "add_ctrl": contexts["add"]["ctrl"]["mean_avg"],
                "select_ctrl": contexts["select"]["ctrl"]["mean_avg"],
            },
        },
    }
    out = {"summary": summary, "rows": rows}
    (HERE / "result.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
