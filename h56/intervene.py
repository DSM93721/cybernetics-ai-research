import json, pathlib
import numpy as np

D = 20; H = 32; C = 2
LR = 0.1
STEPS = 300
SEEDS = 30
LAMBDAS = [1.0, 3.0, 10.0, 30.0, 100.0]
PERM_P = 20000
PERM_SEED = 20261224

def make_task(rng, dir_a, n_tr=100, n_te=200):
    m0 = dir_a.astype(float); m1 = -m0
    Xtr = np.vstack([rng.normal(m0, 1.0, (n_tr, D)), rng.normal(m1, 1.0, (n_tr, D))])
    ytr = np.hstack([np.zeros(n_tr), np.ones(n_tr)]).astype(int)
    Xte = np.vstack([rng.normal(m0, 1.0, (n_te, D)), rng.normal(m1, 1.0, (n_te, D))])
    yte = np.hstack([np.zeros(n_te), np.ones(n_te)]).astype(int)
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

def train(X, y, W1, b1, W2, b2, mode='ctrl', snap=None, fish=None, lam=1.0):
    N = X.shape[0]
    Y = onehot(y)
    for _ in range(STEPS):
        a1, z1, p = fwd(X, W1, b1, W2, b2)
        dz2 = (p - Y) / N
        dW2 = a1.T @ dz2; db2 = dz2.sum(0)
        da1 = dz2 @ W2.T
        dz1 = da1 * (z1 > 0)
        dW1 = X.T @ dz1; db1 = dz1.sum(0)
        if mode == 'ewc_damp':
            W1A, b1A, W2A, b2A = snap
            FW1, Fb1, FW2, Fb2 = fish
            cW1 = (lam * FW1) / (1.0 + lam * FW1)
            cb1 = (lam * Fb1) / (1.0 + lam * Fb1)
            cW2 = (lam * FW2) / (1.0 + lam * FW2)
            cb2 = (lam * Fb2) / (1.0 + lam * Fb2)
            dW1 += cW1 * (W1 - W1A)
            db1 += cb1 * (b1 - b1A)
            dW2 += cW2 * (W2 - W2A)
            db2 += cb2 * (b2 - b2A)
        W2 -= LR * dW2; b2 -= LR * db2
        W1 -= LR * dW1; b1 -= LR * db1
    return W1, b1, W2, b2

def finite(W1, b1, W2, b2):
    return (np.isfinite(W1).all() and np.isfinite(b1).all()
            and np.isfinite(W2).all() and np.isfinite(b2).all())

def perm_p_greater(R, rng):
    obs = R.mean()
    cnt = 0
    for _ in range(PERM_P):
        s = rng.choice([-1.0, 1.0], size=R.shape[0])
        if (s * R).mean() >= obs:
            cnt += 1
    return cnt / PERM_P

dir_a = np.zeros(D); dir_a[0] = 1.0; dir_a[1] = 1.0
dir_b = np.zeros(D); dir_b[0] = 1.0; dir_b[1] = -1.0

rows = []
for seed in range(SEEDS):
    rng = np.random.default_rng(seed)
    Xa, ya, Xat, yat = make_task(rng, dir_a)
    Xb, yb, Xbt, ybt = make_task(rng, dir_b)
    W1, b1, W2, b2 = init(rng)
    W1, b1, W2, b2 = train(Xa, ya, W1, b1, W2, b2)
    accA_before = acc(Xat, yat, W1, b1, W2, b2)
    snap = (W1.copy(), b1.copy(), W2.copy(), b2.copy())
    fish = fisher(Xa, ya, W1, b1, W2, b2)
    W1c, b1c, W2c, b2c = train(Xb, yb, W1, b1, W2, b2)
    fg_ctrl = acc(Xat, yat, W1c, b1c, W2c, b2c) - accA_before
    accB_ctrl = acc(Xbt, ybt, W1c, b1c, W2c, b2c)
    row = dict(seed=seed, accA_before=accA_before, fg_ctrl=fg_ctrl, accB_ctrl=accB_ctrl)
    for lam in LAMBDAS:
        W1d, b1d, W2d, b2d = train(Xb, yb, W1, b1, W2, b2, mode='ewc_damp', snap=snap, fish=fish, lam=lam)
        ok = finite(W1d, b1d, W2d, b2d)
        row[f'fg_damp_{lam:g}'] = acc(Xat, yat, W1d, b1d, W2d, b2d) - accA_before
        row[f'accB_damp_{lam:g}'] = acc(Xbt, ybt, W1d, b1d, W2d, b2d)
        row[f'div_damp_{lam:g}'] = int(not ok)
    rows.append(row)

fg_c = np.array([r['fg_ctrl'] for r in rows])
arm_keys = [f'damp_{lam:g}' for lam in LAMBDAS]
summary = dict(
    seeds=SEEDS,
    mean_forgetting_control=float(fg_c.mean()),
    mean_accA_before=float(np.mean([r['accA_before'] for r in rows])),
    mean_accB_ctrl=float(np.mean([r['accB_ctrl'] for r in rows])),
)
arms = {}
rng_p = np.random.default_rng(PERM_SEED)
for k in arm_keys:
    fg_a = np.array([r['fg_' + k] for r in rows])
    R = fg_a - fg_c
    arms[k] = dict(
        mean_forgetting=float(fg_a.mean()),
        mean_reduction=float(R.mean()),
        perm_one_sided_greater_p=float(perm_p_greater(R, rng_p)),
        n_pos=int((R > 0).sum()), n_neg=int((R < 0).sum()),
        n_diverged=int(sum(r['div_' + k] for r in rows)),
        mean_accB=float(np.mean([r['accB_' + k] for r in rows])),
    )
summary['arms'] = arms
out = dict(summary=summary, rows=rows)

here = pathlib.Path(__file__).resolve().parent
(here / 'result.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
print(json.dumps(summary, indent=2))
