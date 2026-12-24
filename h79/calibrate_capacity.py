"""H79 calibration only: choose hidden widths that actually move control performance."""

import json
import pathlib

import numpy as np


D = 20
C = 5
STEPS = 300
LR = 0.1
LAM = 100.0
SEEDS = 2
WIDTHS = [4, 8, 16, 32, 64, 128]
THETA = 60.0


def make_task(rng, dirs, n_tr=100, n_te=200):
    xtr = np.vstack([rng.normal(dirs[k], 1.0, (n_tr, D)) for k in range(C)])
    ytr = np.hstack([np.full(n_tr, k) for k in range(C)]).astype(int)
    xte = np.vstack([rng.normal(dirs[k], 1.0, (n_te, D)) for k in range(C)])
    yte = np.hstack([np.full(n_te, k) for k in range(C)]).astype(int)
    return xtr, ytr, xte, yte


def init(rng, h):
    return (
        rng.normal(0, 0.3, (D, h)),
        np.zeros(h),
        rng.normal(0, 0.3, (h, C)),
        np.zeros(C),
    )


def fwd(x, p):
    w1, b1, w2, b2 = p
    z1 = x @ w1 + b1
    a1 = np.maximum(z1, 0.0)
    z2 = a1 @ w2 + b2
    z2 = z2 - z2.max(axis=1, keepdims=True)
    pp = np.exp(z2)
    pp /= pp.sum(axis=1, keepdims=True)
    return z1, a1, pp


def acc(x, y, p):
    return float((fwd(x, p)[2].argmax(1) == y).mean())


def onehot(y):
    z = np.zeros((len(y), C))
    z[np.arange(len(y)), y] = 1.0
    return z


def fisher(x, y, p):
    w1, b1, w2, b2 = p
    z1, a1, pp = fwd(x, p)
    dz2 = pp - onehot(y)
    fw2 = ((a1[:, :, None] * dz2[:, None, :]) ** 2).mean(0)
    fb2 = (dz2 ** 2).mean(0)
    dz1 = (dz2 @ w2.T) * (z1 > 0)
    fw1 = ((x[:, :, None] * dz1[:, None, :]) ** 2).mean(0)
    fb1 = (dz1 ** 2).mean(0)
    out = []
    for f in (fw1, fb1, fw2, fb2):
        m = f.mean()
        out.append(f / m if m > 0 else f)
    return tuple(out)


def damped(f):
    return LAM * f / (1.0 + LAM * f)


def train(x, y, p, mode="ctrl", snap=None, fish=None):
    w1, b1, w2, b2 = [a.copy() for a in p]
    yh = onehot(y)
    n = len(x)
    for _ in range(STEPS):
        z1, a1, pp = fwd(x, (w1, b1, w2, b2))
        dz2 = (pp - yh) / n
        gw2 = a1.T @ dz2
        gb2 = dz2.sum(0)
        dz1 = (dz2 @ w2.T) * (z1 > 0)
        gw1 = x.T @ dz1
        gb1 = dz1.sum(0)
        if mode == "ewc":
            w1a, b1a, w2a, b2a = snap
            fw1, fb1, fw2, fb2 = fish
            gw1 += damped(fw1) * (w1 - w1a)
            gb1 += damped(fb1) * (b1 - b1a)
            gw2 += damped(fw2) * (w2 - w2a)
            gb2 += damped(fb2) * (b2 - b2a)
        w1 -= LR * gw1
        b1 -= LR * gb1
        w2 -= LR * gw2
        b2 -= LR * gb2
    return w1, b1, w2, b2


def main():
    theta = np.deg2rad(THETA)
    e = np.eye(D)
    dirs_a = [3.0 * e[k] for k in range(C)]
    dirs_b = [3.0 * (np.cos(theta) * e[k] + np.sin(theta) * e[(k + 1) % C]) for k in range(C)]
    rows = []
    for seed in range(SEEDS):
        rng = np.random.default_rng(seed)
        xa, ya, xat, yat = make_task(rng, dirs_a)
        xb, yb, xbt, ybt = make_task(rng, dirs_b)
        for h in WIDTHS:
            rng_i = np.random.default_rng(700000 + seed * 1000 + h)
            p = train(xa, ya, init(rng_i, h))
            a_before = acc(xat, yat, p)
            snap = tuple(a.copy() for a in p)
            fish = fisher(xa, ya, p)
            row = {"seed": seed, "H": h, "accA_before": a_before}
            for mode in ("ctrl", "ewc"):
                out = train(xb, yb, p, mode=mode, snap=snap, fish=fish)
                aa = acc(xat, yat, out)
                ab = acc(xbt, ybt, out)
                row[f"accA_{mode}"] = aa
                row[f"accB_{mode}"] = ab
                row[f"avg_{mode}"] = (aa + ab) / 2.0
            row["gain"] = row["avg_ewc"] - row["avg_ctrl"]
            rows.append(row)
            print(row, flush=True)
    out = {
        "purpose": "calibration only; not H79 evidence",
        "theta": THETA,
        "seeds": SEEDS,
        "rows": rows,
    }
    (pathlib.Path(__file__).resolve().parent / "calibration.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
