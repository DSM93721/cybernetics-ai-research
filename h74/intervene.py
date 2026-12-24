"""H74: requisite variety -- does context state count V>=K predict performance / EWC gain?

Three context arms on the H59/H60 theta=90 cyclic-label task:
  none: V=1, one head, no context
  bit:  V=2, scalar task id s in {-1,+1} enters the hidden layer
  head: V=2, two task-specific readout heads sharing W1; head A frozen during B
Each arm runs control and damped EWC (lambda=100), 30 seeds.
"""

import json
import pathlib

import numpy as np


D = 20
H = 32
C = 5
LR = 0.1
STEPS = 300
SEEDS = 30
EWC_LAM = 100.0
HERE = pathlib.Path(__file__).resolve().parent


def make_task(rng, dirs, n_tr=100, n_te=200):
    xtr = np.vstack([rng.normal(dirs[k], 1.0, (n_tr, D)) for k in range(C)])
    ytr = np.hstack([np.full(n_tr, k) for k in range(C)]).astype(int)
    xte = np.vstack([rng.normal(dirs[k], 1.0, (n_te, D)) for k in range(C)])
    yte = np.hstack([np.full(n_te, k) for k in range(C)]).astype(int)
    return xtr, ytr, xte, yte


def onehot(y):
    out = np.zeros((y.shape[0], C))
    out[np.arange(y.shape[0]), y] = 1.0
    return out


def init_single(rng):
    return (
        rng.normal(0, 0.3, (D, H)),
        np.zeros(H),
        rng.normal(0, 0.3, (H, C)),
        np.zeros(C),
    )


def init_head(rng):
    return (
        rng.normal(0, 0.3, (D, H)),
        np.zeros(H),
        rng.normal(0, 0.3, (H, C)),
        np.zeros(C),
        rng.normal(0, 0.3, (H, C)),
        np.zeros(C),
    )


def fwd_std(x, w1, b1, w2, b2):
    z1 = x @ w1 + b1
    a1 = np.maximum(z1, 0.0)
    z2 = a1 @ w2 + b2
    z2 -= z2.max(axis=1, keepdims=True)
    p = np.exp(z2)
    p /= p.sum(axis=1, keepdims=True)
    return a1, z1, p


def acc_std(x, y, w1, b1, w2, b2):
    _, _, p = fwd_std(x, w1, b1, w2, b2)
    return float((p.argmax(axis=1) == y).mean())


def fisher_std(x, y, w1, b1, w2, b2):
    a1, z1, p = fwd_std(x, w1, b1, w2, b2)
    dz2 = p - onehot(y)
    f_w2 = ((a1[:, :, None] * dz2[:, None, :]) ** 2).mean(axis=0)
    f_b2 = (dz2 ** 2).mean(axis=0)
    da1 = dz2 @ w2.T
    dz1 = da1 * (z1 > 0)
    f_w1 = ((x[:, :, None] * dz1[:, None, :]) ** 2).mean(axis=0)
    f_b1 = (dz1 ** 2).mean(axis=0)
    return tuple(_normalize(f) for f in (f_w1, f_b1, f_w2, f_b2))


def _normalize(f):
    m = f.mean()
    return f / m if m > 0 else f


def train_std(x, y, w1, b1, w2, b2, mode="ctrl", snap=None, fish=None, lam=1.0):
    n = x.shape[0]
    target = onehot(y)
    for _ in range(STEPS):
        a1, z1, p = fwd_std(x, w1, b1, w2, b2)
        dz2 = (p - target) / n
        gw2 = a1.T @ dz2
        gb2 = dz2.sum(axis=0)
        dz1 = (dz2 @ w2.T) * (z1 > 0)
        gw1 = x.T @ dz1
        gb1 = dz1.sum(axis=0)
        if mode == "ewc":
            w1a, b1a, w2a, b2a = snap
            fw1, fb1, fw2, fb2 = fish
            gw1 += _damped(lam, fw1) * (w1 - w1a)
            gb1 += _damped(lam, fb1) * (b1 - b1a)
            gw2 += _damped(lam, fw2) * (w2 - w2a)
            gb2 += _damped(lam, fb2) * (b2 - b2a)
        w2 = w2 - LR * gw2
        b2 = b2 - LR * gb2
        w1 = w1 - LR * gw1
        b1 = b1 - LR * gb1
    return w1, b1, w2, b2


def _damped(lam, fisher):
    return (lam * fisher) / (1.0 + lam * fisher)


def fwd_bit(x, s, w1, b1, c, w2, b2):
    z1 = x @ w1 + b1 + s * c
    a1 = np.maximum(z1, 0.0)
    z2 = a1 @ w2 + b2
    z2 -= z2.max(axis=1, keepdims=True)
    p = np.exp(z2)
    p /= p.sum(axis=1, keepdims=True)
    return a1, z1, p


def acc_bit(x, y, s, w1, b1, c, w2, b2):
    _, _, p = fwd_bit(x, s, w1, b1, c, w2, b2)
    return float((p.argmax(axis=1) == y).mean())


def fisher_bit(x, y, s, w1, b1, c, w2, b2):
    a1, z1, p = fwd_bit(x, s, w1, b1, c, w2, b2)
    dz2 = p - onehot(y)
    f_w2 = ((a1[:, :, None] * dz2[:, None, :]) ** 2).mean(axis=0)
    f_b2 = (dz2 ** 2).mean(axis=0)
    dz1 = (dz2 @ w2.T) * (z1 > 0)
    f_w1 = ((x[:, :, None] * dz1[:, None, :]) ** 2).mean(axis=0)
    f_b1 = (dz1 ** 2).mean(axis=0)
    f_c = (dz1 ** 2).mean(axis=0)
    return tuple(_normalize(f) for f in (f_w1, f_b1, f_w2, f_b2, f_c))


def train_bit(x, y, s, w1, b1, c, w2, b2, mode="ctrl", snap=None, fish=None, lam=1.0):
    n = x.shape[0]
    target = onehot(y)
    for _ in range(STEPS):
        a1, z1, p = fwd_bit(x, s, w1, b1, c, w2, b2)
        dz2 = (p - target) / n
        gw2 = a1.T @ dz2
        gb2 = dz2.sum(axis=0)
        dz1 = (dz2 @ w2.T) * (z1 > 0)
        gw1 = x.T @ dz1
        gb1 = dz1.sum(axis=0)
        gc = s * dz1.sum(axis=0)
        if mode == "ewc":
            w1a, b1a, w2a, b2a, ca = snap
            fw1, fb1, fw2, fb2, fc = fish
            gw1 += _damped(lam, fw1) * (w1 - w1a)
            gb1 += _damped(lam, fb1) * (b1 - b1a)
            gw2 += _damped(lam, fw2) * (w2 - w2a)
            gb2 += _damped(lam, fb2) * (b2 - b2a)
            gc += _damped(lam, fc) * (c - ca)
        w2 = w2 - LR * gw2
        b2 = b2 - LR * gb2
        w1 = w1 - LR * gw1
        b1 = b1 - LR * gb1
        c = c - LR * gc
    return w1, b1, c, w2, b2


def train_head_a(x, y, w1, b1, w2, b2):
    return train_std(x, y, w1, b1, w2, b2)


def fisher_head(x, y, w1, b1, w2, b2):
    a1, z1, p = fwd_std(x, w1, b1, w2, b2)
    dz2 = p - onehot(y)
    dz1 = (dz2 @ w2.T) * (z1 > 0)
    f_w1 = ((x[:, :, None] * dz1[:, None, :]) ** 2).mean(axis=0)
    f_b1 = (dz1 ** 2).mean(axis=0)
    return _normalize(f_w1), _normalize(f_b1)


def train_head_b(x, y, w1, b1, w2b, b2b, mode="ctrl", snap=None, fish=None, lam=1.0):
    n = x.shape[0]
    target = onehot(y)
    for _ in range(STEPS):
        a1, z1, p = fwd_std(x, w1, b1, w2b, b2b)
        dz2 = (p - target) / n
        gw2b = a1.T @ dz2
        gb2b = dz2.sum(axis=0)
        dz1 = (dz2 @ w2b.T) * (z1 > 0)
        gw1 = x.T @ dz1
        gb1 = dz1.sum(axis=0)
        if mode == "ewc":
            w1a, b1a = snap
            fw1, fb1 = fish
            gw1 += _damped(lam, fw1) * (w1 - w1a)
            gb1 += _damped(lam, fb1) * (b1 - b1a)
        w2b = w2b - LR * gw2b
        b2b = b2b - LR * gb2b
        w1 = w1 - LR * gw1
        b1 = b1 - LR * gb1
    return w1, b1, w2b, b2b


DIRS_A = [np.eye(D)[k] * 3.0 for k in range(C)]
DIRS_B = [np.eye(D)[(k + 1) % C] * 3.0 for k in range(C)]


def run_seed(seed):
    row = {"seed": seed}

    # none: V=1
    rng = np.random.default_rng(seed)
    xa, ya, xat, yat = make_task(rng, DIRS_A)
    xb, yb, xbt, ybt = make_task(rng, DIRS_B)
    w1, b1, w2, b2 = init_single(rng)
    w1, b1, w2, b2 = train_std(xa, ya, w1, b1, w2, b2)
    row["accA_before_none"] = acc_std(xat, yat, w1, b1, w2, b2)
    snap = (w1.copy(), b1.copy(), w2.copy(), b2.copy())
    fish = fisher_std(xa, ya, w1, b1, w2, b2)
    for mode in ("ctrl", "ewc"):
        out = train_std(xb, yb, w1.copy(), b1.copy(), w2.copy(), b2.copy(),
                        mode=mode, snap=snap, fish=fish, lam=EWC_LAM)
        aa = acc_std(xat, yat, *out)
        ab = acc_std(xbt, ybt, *out)
        row[f"accA_none_{mode}"] = aa
        row[f"accB_none_{mode}"] = ab
        row[f"avg_none_{mode}"] = (aa + ab) / 2.0

    # bit: V=2, one scalar task context in {-1,+1}
    rng = np.random.default_rng(seed)
    xa, ya, xat, yat = make_task(rng, DIRS_A)
    xb, yb, xbt, ybt = make_task(rng, DIRS_B)
    w1, b1, w2, b2 = init_single(rng)
    c = rng.normal(0, 0.3, H)
    w1, b1, c, w2, b2 = train_bit(xa, ya, -1.0, w1, b1, c, w2, b2)
    row["accA_before_bit"] = acc_bit(xat, yat, -1.0, w1, b1, c, w2, b2)
    snap = (w1.copy(), b1.copy(), w2.copy(), b2.copy(), c.copy())
    fish = fisher_bit(xa, ya, -1.0, w1, b1, c, w2, b2)
    for mode in ("ctrl", "ewc"):
        out = train_bit(xb, yb, 1.0, w1.copy(), b1.copy(), c.copy(), w2.copy(), b2.copy(),
                        mode=mode, snap=snap, fish=fish, lam=EWC_LAM)
        aa = acc_bit(xat, yat, -1.0, *out)
        ab = acc_bit(xbt, ybt, 1.0, *out)
        aa_wrong = acc_bit(xat, yat, 1.0, *out)
        ab_wrong = acc_bit(xbt, ybt, -1.0, *out)
        row[f"accA_bit_{mode}"] = aa
        row[f"accB_bit_{mode}"] = ab
        row[f"avg_bit_{mode}"] = (aa + ab) / 2.0
        row[f"wrong_context_avg_bit_{mode}"] = (aa_wrong + ab_wrong) / 2.0

    # head: V=2, two readout heads; A head frozen after A
    rng = np.random.default_rng(seed)
    xa, ya, xat, yat = make_task(rng, DIRS_A)
    xb, yb, xbt, ybt = make_task(rng, DIRS_B)
    w1, b1, w2a, b2a, w2b0, b2b0 = init_head(rng)
    w1, b1, w2a, b2a = train_head_a(xa, ya, w1, b1, w2a, b2a)
    row["accA_before_head"] = acc_std(xat, yat, w1, b1, w2a, b2a)
    snap = (w1.copy(), b1.copy())
    fish = fisher_head(xa, ya, w1, b1, w2a, b2a)
    for mode in ("ctrl", "ewc"):
        w1x, b1x, w2bx, b2bx = train_head_b(
            xb, yb, w1.copy(), b1.copy(), w2b0.copy(), b2b0.copy(),
            mode=mode, snap=snap, fish=fish, lam=EWC_LAM,
        )
        aa = acc_std(xat, yat, w1x, b1x, w2a, b2a)
        ab = acc_std(xbt, ybt, w1x, b1x, w2bx, b2bx)
        row[f"accA_head_{mode}"] = aa
        row[f"accB_head_{mode}"] = ab
        row[f"avg_head_{mode}"] = (aa + ab) / 2.0

    return row


def main():
    rows = [run_seed(seed) for seed in range(SEEDS)]
    contexts = {}
    for context in ("none", "bit", "head"):
        contexts[context] = {}
        for mode in ("ctrl", "ewc"):
            aa = np.array([r[f"accA_{context}_{mode}"] for r in rows])
            ab = np.array([r[f"accB_{context}_{mode}"] for r in rows])
            av = np.array([r[f"avg_{context}_{mode}"] for r in rows])
            contexts[context][mode] = {
                "mean_avg": float(av.mean()),
                "mean_accA": float(aa.mean()),
                "mean_accB": float(ab.mean()),
                "values": [float(v) for v in av],
            }
        contexts[context]["gain_ewc"] = [
            float(r[f"avg_{context}_ewc"] - r[f"avg_{context}_ctrl"]) for r in rows
        ]
        contexts[context]["mean_gain_ewc"] = float(np.mean(contexts[context]["gain_ewc"]))

    none_ctrl = np.array(contexts["none"]["ctrl"]["values"])
    bit_ctrl = np.array(contexts["bit"]["ctrl"]["values"])
    head_ctrl = np.array(contexts["head"]["ctrl"]["values"])
    paired = {
        "context_gain_bit": [float(v) for v in bit_ctrl - none_ctrl],
        "context_gain_head": [float(v) for v in head_ctrl - none_ctrl],
        "head_minus_bit": [float(v) for v in head_ctrl - bit_ctrl],
        "ewc_gain_none": contexts["none"]["gain_ewc"],
        "ewc_gain_bit": contexts["bit"]["gain_ewc"],
        "ewc_gain_head": contexts["head"]["gain_ewc"],
    }
    summary = {
        "seeds": SEEDS,
        "task": "theta=90 cyclic label permutation",
        "EWC_lambda": EWC_LAM,
        "contexts": contexts,
        "paired": paired,
        "decision_inputs": {
            "none_ctrl_mean": float(none_ctrl.mean()),
            "bit_ctrl_mean": float(bit_ctrl.mean()),
            "head_ctrl_mean": float(head_ctrl.mean()),
            "head_minus_bit_mean": float((head_ctrl - bit_ctrl).mean()),
            "context_gain_bit_mean": float((bit_ctrl - none_ctrl).mean()),
            "context_gain_head_mean": float((head_ctrl - none_ctrl).mean()),
            "ewc_gain_none_mean": contexts["none"]["mean_gain_ewc"],
            "ewc_gain_bit_mean": contexts["bit"]["mean_gain_ewc"],
            "ewc_gain_head_mean": contexts["head"]["mean_gain_ewc"],
            "bit_wrong_context_ctrl_mean": float(
                np.mean([r["wrong_context_avg_bit_ctrl"] for r in rows])
            ),
            "bit_wrong_context_ewc_mean": float(
                np.mean([r["wrong_context_avg_bit_ewc"] for r in rows])
            ),
        },
        "preregistered_thresholds": {
            "H74a": "none ctrl<=0.70; bit/head ctrl>=0.85; both paired gains p<0.05 one-sided",
            "H74b": "abs(head_ctrl-bit_ctrl)<=0.05",
            "H74c": "bit and head EWC gains both >0 with paired p<0.05 one-sided",
        },
        "checks": {
            "H74a_static_inputs": bool(
                contexts["none"]["ctrl"]["mean_avg"] <= 0.70
                and contexts["bit"]["ctrl"]["mean_avg"] >= 0.85
                and contexts["head"]["ctrl"]["mean_avg"] >= 0.85
            ),
            "H74b_static": bool(
                abs(contexts["head"]["ctrl"]["mean_avg"]
                    - contexts["bit"]["ctrl"]["mean_avg"]) <= 0.05
            ),
            "H74c_static": bool(
                contexts["bit"]["mean_gain_ewc"] > 0
                and contexts["head"]["mean_gain_ewc"] > 0
            ),
        },
    }
    out = {"summary": summary, "rows": rows}
    (HERE / "result.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
