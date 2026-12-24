import json, pathlib
import numpy as np

D = 20; H = 32; C = 5
LR = 0.1
STEPS = 300
SEEDS = 30
EWC_LAM = 100.0
BINS = 10

def make_task(rng, dirs, n_tr=100, n_te=200):
    Xtr = np.vstack([rng.normal(dirs[k], 1.0, (n_tr, D)) for k in range(C)])
    ytr = np.hstack([np.full(n_tr, k) for k in range(C)]).astype(int)
    Xte = np.vstack([rng.normal(dirs[k], 1.0, (n_te, D)) for k in range(C)])
    yte = np.hstack([np.full(n_te, k) for k in range(C)]).astype(int)
    return Xtr, ytr, Xte, yte

def init(rng):
    W1 = rng.normal(0, 0.3, (D, H)); b1 = np.zeros(H)
    W2 = rng.normal(0, 0.3, (H, C)); b2 = np.zeros(C)
    return W1, b1, W2, b2

def fwd(X, W1, b1, W2, b2):
    z1 = X @ W1 + b1
    a1 = np.maximum(z1, 0.0)
    z2 = a1 @ W2 + b2
    z2 = z2 - z2.max(axis=1, keepdims=True)
    p = np.exp(z2); p /= p.sum(axis=1, keepdims=True)
    return a1, z1, p

def acc(X, y, W1, b1, W2, b2):
    _, _, p = fwd(X, W1, b1, W2, b2)
    return float((p.argmax(1) == y).mean())

def evalstats(X, y, W1, b1, W2, b2):
    _, _, p = fwd(X, W1, b1, W2, b2)
    conf = p.max(1); pred = p.argmax(1); correct = pred == y
    accv = float(correct.mean())
    idx = np.minimum((conf * BINS).astype(int), BINS - 1)
    e = 0.0
    for b in range(BINS):
        m = idx == b
        if m.sum() > 0:
            e += (m.sum() / len(y)) * abs(correct[m].astype(float).mean() - conf[m].mean())
    cw = float(conf[~correct].mean()) if (~correct).any() else float('nan')
    cc = float(conf[correct].mean()) if correct.any() else float('nan')
    return accv, float(e), cw, cc

def onehot(y):
    Y = np.zeros((y.shape[0], C)); Y[np.arange(y.shape[0]), y] = 1.0
    return Y

def fisher(X, y, W1, b1, W2, b2):
    a1, z1, p = fwd(X, W1, b1, W2, b2)
    dz2 = p - onehot(y)
    dW2_s = a1[:, :, None] * dz2[:, None, :]
    db2_s = dz2
    da1 = dz2 @ W2.T
    dz1 = da1 * (z1 > 0)
    dW1_s = X[:, :, None] * dz1[:, None, :]
    db1_s = dz1
    F_W1 = (dW1_s ** 2).mean(0)
    F_b1 = (db1_s ** 2).mean(0)
    F_W2 = (dW2_s ** 2).mean(0)
    F_b2 = (db2_s ** 2).mean(0)
    for F in (F_W1, F_b1, F_W2, F_b2):
        m = F.mean()
        if m > 0:
            F /= m
    return F_W1, F_b1, F_W2, F_b2

def train_ewc(X, y, W1, b1, W2, b2, snap, fish, lam=EWC_LAM):
    N = X.shape[0]; Y = onehot(y)
    for _ in range(STEPS):
        a1, z1, p = fwd(X, W1, b1, W2, b2)
        dz2 = (p - Y) / N
        dW2 = a1.T @ dz2; db2 = dz2.sum(0)
        da1 = dz2 @ W2.T
        dz1 = da1 * (z1 > 0)
        dW1 = X.T @ dz1; db1 = dz1.sum(0)
        W1A, b1A, W2A, b2A = snap
        FW1, Fb1, FW2, Fb2 = fish
        dW1 += (lam * FW1) / (1.0 + lam * FW1) * (W1 - W1A)
        db1 += (lam * Fb1) / (1.0 + lam * Fb1) * (b1 - b1A)
        dW2 += (lam * FW2) / (1.0 + lam * FW2) * (W2 - W2A)
        db2 += (lam * Fb2) / (1.0 + lam * Fb2) * (b2 - b2A)
        W2 -= LR * dW2; b2 -= LR * db2
        W1 -= LR * dW1; b1 -= LR * db1
    return W1, b1, W2, b2

def ce_step(X, y, W1, b1, W2, b2):
    N = X.shape[0]; Y = onehot(y)
    a1, z1, p = fwd(X, W1, b1, W2, b2)
    dz2 = (p - Y) / N
    dW2 = a1.T @ dz2; db2 = dz2.sum(0)
    da1 = dz2 @ W2.T
    dz1 = da1 * (z1 > 0)
    dW1 = X.T @ dz1; db1 = dz1.sum(0)
    W2 -= LR * dW2; b2 -= LR * db2
    W1 -= LR * dW1; b1 -= LR * db1
    return W1, b1, W2, b2

dirs_A = [np.eye(D)[k] * 3.0 for k in range(C)]
dirs_B = [(np.eye(D)[k] + np.eye(D)[(k + 1) % C]) / np.sqrt(2.0) * 3.0 for k in range(C)]

rows = []
for seed in range(SEEDS):
    rng = np.random.default_rng(seed)
    Xa, ya, Xat, yat = make_task(rng, dirs_A)
    Xb, yb, Xbt, ybt = make_task(rng, dirs_B)
    W1, b1, W2, b2 = init(rng)
    for _ in range(STEPS):
        W1, b1, W2, b2 = ce_step(Xa, ya, W1, b1, W2, b2)
    snap = (W1.copy(), b1.copy(), W2.copy(), b2.copy())
    fish = fisher(Xa, ya, W1, b1, W2, b2)
    W1e, b1e, W2e, b2e = train_ewc(Xb, yb, W1.copy(), b1.copy(), W2.copy(), b2.copy(), snap, fish)
    acc_e, ece_e, cw_e, cc_e = evalstats(Xat, yat, W1e, b1e, W2e, b2e)
    W1t, b1t, W2t, b2t = W1.copy(), b1.copy(), W2.copy(), b2.copy()
    a0 = acc(Xat, yat, W1t, b1t, W2t, b2t)
    best = (abs(a0 - acc_e), 0, W1t.copy(), b1t.copy(), W2t.copy(), b2t.copy())
    for step in range(1, STEPS + 1):
        W1t, b1t, W2t, b2t = ce_step(Xb, yb, W1t, b1t, W2t, b2t)
        a = acc(Xat, yat, W1t, b1t, W2t, b2t)
        if abs(a - acc_e) < best[0]:
            best = (abs(a - acc_e), step, W1t.copy(), b1t.copy(), W2t.copy(), b2t.copy())
    _, mstep, W1m, b1m, W2m, b2m = best
    acc_m, ece_m, cw_m, cc_m = evalstats(Xat, yat, W1m, b1m, W2m, b2m)
    rows.append(dict(seed=seed, acc_e=acc_e, ece_e=ece_e, cw_e=cw_e, cc_e=cc_e,
                     acc_m=acc_m, ece_m=ece_m, cw_m=cw_m, cc_m=cc_m, step=mstep))

summary = dict(
    seeds=SEEDS,
    mean_acc_ewc=float(np.mean([r['acc_e'] for r in rows])),
    mean_acc_matched=float(np.mean([r['acc_m'] for r in rows])),
    mean_abs_acc_diff=float(np.mean([abs(r['acc_e'] - r['acc_m']) for r in rows])),
    mean_step=float(np.mean([r['step'] for r in rows])),
    mean_ece_ewc=float(np.mean([r['ece_e'] for r in rows])),
    mean_ece_matched=float(np.mean([r['ece_m'] for r in rows])),
)
d_ece = np.array([r['ece_m'] - r['ece_e'] for r in rows])
summary['ece_drop'] = float(d_ece.mean())
summary['ece_pos'] = int((d_ece > 0).sum())
summary['cw_ewc'] = float(np.nanmean([r['cw_e'] for r in rows]))
summary['cw_matched'] = float(np.nanmean([r['cw_m'] for r in rows]))
summary['cc_ewc'] = float(np.nanmean([r['cc_e'] for r in rows]))
summary['cc_matched'] = float(np.nanmean([r['cc_m'] for r in rows]))
out = dict(summary=summary, rows=rows)
here = pathlib.Path(__file__).resolve().parent
(here / 'result.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
print(json.dumps(summary, indent=2))
