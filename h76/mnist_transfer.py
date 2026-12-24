"""H76: transfer the theta -> damped-EWC net-gain curve to real MNIST pixels."""

import json
import pathlib
import time

import numpy as np
import torch


HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "mnist.npz"
D = 784
H = 64
C = 5
SEEDS = 8
STEPS = 300
LR = 0.1
EWC_LAM = 100.0
THETAS = [0.0, 30.0, 45.0, 60.0, 90.0]
N_TRAIN_PER_CLASS = 300
N_TEST_PER_CLASS = 100

torch.set_num_threads(2)


def preprocess(images):
    x = (images.astype(np.float32) / 255.0 - 0.1307) / 0.3081
    return torch.tensor(x.reshape(len(x), -1), dtype=torch.float32)


def onehot(y):
    out = torch.zeros((len(y), C))
    out[torch.arange(len(y)), torch.tensor(y, dtype=torch.long)] = 1.0
    return out


def init_params(rng):
    w1 = torch.tensor(rng.normal(0.0, np.sqrt(2.0 / D), (D, H)), dtype=torch.float32)
    b1 = torch.zeros(H)
    w2 = torch.tensor(rng.normal(0.0, 1.0 / np.sqrt(H), (H, C)), dtype=torch.float32)
    b2 = torch.zeros(C)
    return w1, b1, w2, b2


def fwd(x, params):
    w1, b1, w2, b2 = params
    z1 = x @ w1 + b1
    a1 = torch.relu(z1)
    z2 = a1 @ w2 + b2
    z2 = z2 - z2.max(1, keepdim=True).values
    p = torch.exp(z2)
    p = p / p.sum(1, keepdim=True)
    return z1, a1, p


def accuracy(x, y, params):
    _, _, p = fwd(x, params)
    return float((p.argmax(1).numpy() == y).mean())


def fisher(x, y, params):
    w1, b1, w2, b2 = params
    z1, a1, p = fwd(x, params)
    target = onehot(y)
    dz2 = p - target
    fw2 = (a1 ** 2).T @ (dz2 ** 2) / len(x)
    fb2 = (dz2 ** 2).mean(0)
    dz1 = (dz2 @ w2.T) * (z1 > 0)
    fw1 = (x ** 2).T @ (dz1 ** 2) / len(x)
    fb1 = (dz1 ** 2).mean(0)
    return tuple(_normalize(f) for f in (fw1, fb1, fw2, fb2))


def _normalize(f):
    m = f.mean()
    return f / m if float(m) > 0 else f


def damped(lam, f):
    return (lam * f) / (1.0 + lam * f)


def train(x, y, params, mode="ctrl", snap=None, fish=None, lam=1.0):
    w1, b1, w2, b2 = [p.clone() for p in params]
    target = onehot(y)
    n = len(x)
    for _ in range(STEPS):
        z1, a1, p = fwd(x, (w1, b1, w2, b2))
        dz2 = (p - target) / n
        gw2 = a1.T @ dz2
        gb2 = dz2.sum(0)
        dz1 = (dz2 @ w2.T) * (z1 > 0)
        gw1 = x.T @ dz1
        gb1 = dz1.sum(0)
        if mode == "ewc":
            w1a, b1a, w2a, b2a = snap
            fw1, fb1, fw2, fb2 = fish
            gw1 = gw1 + damped(lam, fw1) * (w1 - w1a)
            gb1 = gb1 + damped(lam, fb1) * (b1 - b1a)
            gw2 = gw2 + damped(lam, fw2) * (w2 - w2a)
            gb2 = gb2 + damped(lam, fb2) * (b2 - b2a)
        w1 = w1 - LR * gw1
        b1 = b1 - LR * gb1
        w2 = w2 - LR * gw2
        b2 = b2 - LR * gb2
    return w1, b1, w2, b2


def draw_indices(labels, per_class, rng):
    return np.concatenate(
        [rng.choice(np.where(labels == k)[0], per_class, replace=False) for k in range(C)]
    )


def mixed_labels(original, q, u):
    shifted = (original - 1) % C
    return np.where(u < q, shifted, original)


def main():
    started = time.time()
    raw = np.load(DATA)
    xtr_img = raw["x_train"]
    ytr_all = raw["y_train"].astype(np.int64)
    xte_img = raw["x_test"]
    yte_all = raw["y_test"].astype(np.int64)

    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in range(SEEDS):
        data_rng = np.random.default_rng(7600 + seed)
        init_rng = np.random.default_rng(8600 + seed)
        mask_rng = np.random.default_rng(9600 + seed)
        tr_idx = draw_indices(ytr_all, N_TRAIN_PER_CLASS, data_rng)
        te_idx = draw_indices(yte_all, N_TEST_PER_CLASS, data_rng)
        xa_tr, ya = preprocess(xtr_img[tr_idx]), ytr_all[tr_idx]
        xa_te, ya_te = preprocess(xte_img[te_idx]), yte_all[te_idx]
        u_tr = mask_rng.uniform(size=len(ya))
        u_te = mask_rng.uniform(size=len(ya_te))

        params_a = init_params(init_rng)
        params_a = train(xa_tr, ya, params_a, mode="ctrl")
        acc_a = accuracy(xa_te, ya_te, params_a)
        snap = tuple(p.clone() for p in params_a)
        fish = fisher(xa_tr, ya, params_a)
        print(f"seed {seed} A acc {acc_a:.4f} elapsed {time.time()-started:.1f}s", flush=True)

        for theta in THETAS:
            q = float(np.sin(np.deg2rad(theta)) ** 2)
            yb_tr = mixed_labels(ya, q, u_tr)
            yb_te = mixed_labels(ya_te, q, u_te)
            row = {
                "seed": seed,
                "theta": theta,
                "q": q,
                "accA_before": acc_a,
            }
            for mode in ("ctrl", "ewc"):
                out = train(xa_tr, yb_tr, snap, mode=mode, snap=snap, fish=fish, lam=EWC_LAM)
                aa = accuracy(xa_te, ya_te, out)
                ab = accuracy(xa_te, yb_te, out)
                row[f"accA_{mode}"] = aa
                row[f"accB_{mode}"] = ab
                row[f"avg_{mode}"] = (aa + ab) / 2.0
            rows.append(row)
            checkpoint.write_text(
                json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8"
            )
        print(f"seed {seed} done elapsed {time.time()-started:.1f}s", flush=True)

    summary = {}
    for theta in THETAS:
        rr = [r for r in rows if r["theta"] == theta]
        gains = [r["avg_ewc"] - r["avg_ctrl"] for r in rr]
        summary[f"{theta:g}"] = {
            "q": rr[0]["q"],
            "n": len(rr),
            "mean_ctrl": float(np.mean([r["avg_ctrl"] for r in rr])),
            "mean_ewc": float(np.mean([r["avg_ewc"] for r in rr])),
            "mean_gain": float(np.mean(gains)),
            "mean_accA_ctrl": float(np.mean([r["accA_ctrl"] for r in rr])),
            "mean_accB_ctrl": float(np.mean([r["accB_ctrl"] for r in rr])),
            "mean_accA_ewc": float(np.mean([r["accA_ewc"] for r in rr])),
            "mean_accB_ewc": float(np.mean([r["accB_ewc"] for r in rr])),
            "gain_values": [float(v) for v in gains],
            "n_pos": int(np.sum(np.array(gains) > 0)),
        }
    out = {
        "config": {
            "dataset": "MNIST npz (TensorFlow/Keras mirror)",
            "sha256": "731c5ac602752760c8e48fbffcf8c3b850d9dc2a2aedcf2cc48468fc17b673d1",
            "classes": [0, 1, 2, 3, 4],
            "n_train_per_class": N_TRAIN_PER_CLASS,
            "n_test_per_class": N_TEST_PER_CLASS,
            "seeds": SEEDS,
            "D": D,
            "H": H,
            "C": C,
            "steps": STEPS,
            "lr": LR,
            "EWC_lambda": EWC_LAM,
            "theta_grid": THETAS,
            "q": "sin(theta)^2",
            "B_label": "if u<q: (digit-1) mod 5 else digit",
            "arms": ["ctrl", "ewc"],
        },
        "summary": summary,
        "rows": rows,
        "elapsed_seconds": float(time.time() - started),
    }
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
