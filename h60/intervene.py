import json, pathlib
import numpy as np

D = 20; H = 32; C = 5
LR = 0.1
STEPS = 300
SEEDS = 30
LAMS = [1.0, 10.0, 100.0]

def make_task(rng, dirs, n_tr=100, n_te=200):
    Xtr = np.vstack([rng.normal(dirs[k], 1.0, (n_tr, D)) for k in range(C)])
    ytr = np.hstack([np.full(n_tr, k) for k in range(C)]).astype(int)
    Xte = np.vstack([rng.normal(dirs[k], 1.0, (n_te, D)) for k in range(C)])
    yte = np.hstack([np.full(n_te, k) for k in range(C)]).astype(int)
    return Xtr, ytr, Xte, yte

def init(rng):
    W1 = rng.normal(0, 0.3, (D, H)); b1 = np.zeros(H)
    W2A = rng.normal(0, 0.3, (H, C)); b2A = np.zeros(C)
    W2B = rng.normal(0, 0.3, (H, C)); b2B = np.zeros(C)
    return W1, b1, W2A, b2A, W2B, b2B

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

def train_head(X, y, W1, b1, W2, b2):
    N = X.shape[0]; Y = onehot(y)
    for _ in range(STEPS):
        a1, z1, p = fwd(X, W1, b1, W2, b2)
        dz2 = (p - Y) / N
        gW2 = a1.T @ dz2; gb2 = dz2.sum(0)
        da1 = dz2 @ W2.T
        dz1 = da1 * (z1 > 0)
        gW1 = X.T @ dz1; gb1 = dz1.sum(0)
        W2 -= LR * gW2; b2 -= LR * gb2
        W1 -= LR * gW1; b1 -= LR * gb1
    return W1, b1, W2, b2

def fisher_shared(X, y, W1, b1, W2, b2):
    a1, z1, p = fwd(X, W1, b1, W2, b2)
    dz2 = p - onehot(y)
    da1 = dz2 @ W2.T
    dz1 = da1 * (z1 > 0)
    dW1_s = X[:, :, None] * dz1[:, None, :]
    db1_s = dz1
    FW1 = (dW1_s ** 2).mean(0)
    Fb1 = (db1_s ** 2).mean(0)
    for F in (FW1, Fb1):
        m = F.mean()
        if m > 0:
            F /= m
    return FW1, Fb1

def train_B(Xb, yb, W1, b1, W2A, b2A, W2B, b2B, mode='ctrl', snap=None, fish=None, lam=1.0, Xa=None, ya=None):
    use_reh = mode in ('reh', 'reh_ewc')
    use_ewc = mode in ('ewc', 'reh_ewc')
    Nb = Xb.shape[0]; Yb = onehot(yb)
    if use_reh:
        Na = Xa.shape[0]; Ya = onehot(ya)
    for _ in range(STEPS):
        a1, z1, p = fwd(Xb, W1, b1, W2B, b2B)
        dz2 = (p - Yb) / Nb
        gW2B = a1.T @ dz2; gb2B = dz2.sum(0)
        da1 = dz2 @ W2B.T
        dz1 = da1 * (z1 > 0)
        gW1 = Xb.T @ dz1; gb1 = dz1.sum(0)
        if use_reh:
            a1a, z1a, pa = fwd(Xa, W1, b1, W2A, b2A)
            dz2a = (pa - Ya) / Na
            da1a = dz2a @ W2A.T
            dz1a = da1a * (z1a > 0)
            gW1 = gW1 + Xa.T @ dz1a; gb1 = gb1 + dz1a.sum(0)
        if use_ewc:
            W1A, b1A = snap
            FW1, Fb1 = fish
            gW1 = gW1 + (lam * FW1) / (1.0 + lam * FW1) * (W1 - W1A)
            gb1 = gb1 + (lam * Fb1) / (1.0 + lam * Fb1) * (b1 - b1A)
        W2B -= LR * gW2B; b2B -= LR * gb2B
        W1 -= LR * gW1; b1 -= LR * gb1
    return W1, b1, W2B, b2B

dirs_A = [np.eye(D)[k] * 3.0 for k in range(C)]
dirs_B = [np.eye(D)[(k + 1) % C] * 3.0 for k in range(C)]

rows = []
for seed in range(SEEDS):
    rng = np.random.default_rng(seed)
    Xa, ya, Xat, yat = make_task(rng, dirs_A)
    Xb, yb, Xbt, ybt = make_task(rng, dirs_B)
    W1, b1, W2A, b2A, W2B, b2B = init(rng)
    W1, b1, W2A, b2A = train_head(Xa, ya, W1, b1, W2A, b2A)
    accA_before = acc(Xat, yat, W1, b1, W2A, b2A)
    snap = (W1.copy(), b1.copy())
    fish = fisher_shared(Xa, ya, W1, b1, W2A, b2A)
    row = dict(seed=seed, accA_before=accA_before)
    def run_arm(key, mode, lam):
        W1x, b1x, W2Bx, b2Bx = train_B(Xb, yb, W1, b1, W2A, b2A, W2B, b2B, mode=mode,
                                       snap=snap, fish=fish, lam=lam, Xa=Xa, ya=ya)
        aA = acc(Xat, yat, W1x, b1x, W2A, b2A)
        aB = acc(Xbt, ybt, W1x, b1x, W2Bx, b2Bx)
        row[f'fg_{key}'] = aA - accA_before
        row[f'accA_{key}'] = aA
        row[f'accB_{key}'] = aB
        row[f'avg_{key}'] = (aA + aB) / 2.0
    run_arm('ctrl', 'ctrl', 1.0)
    run_arm('reh', 'reh', 1.0)
    for lam in LAMS:
        run_arm(f'ewc{lam:g}', 'ewc', lam)
        run_arm(f'comb{lam:g}', 'reh_ewc', lam)
    rows.append(row)

arm_keys = ['ctrl', 'reh'] + [f'ewc{lam:g}' for lam in LAMS] + [f'comb{lam:g}' for lam in LAMS]
avg_c = np.array([r['avg_ctrl'] for r in rows])
fg_c = np.array([r['fg_ctrl'] for r in rows])
summary = dict(seeds=SEEDS, C=C, avgA_before=float(np.mean([r['accA_before'] for r in rows])))
arms = {}
for k in arm_keys:
    avg_a = np.array([r['avg_' + k] for r in rows])
    d = avg_a - avg_c
    arms[k] = dict(mean_avg=float(avg_a.mean()),
                   mean_avg_diff=float(d.mean()),
                   avg_n_pos=int((d > 0).sum()), avg_n_neg=int((d < 0).sum()),
                   mean_fg=float(np.mean([r['fg_' + k] for r in rows])),
                   mean_accA=float(np.mean([r['accA_' + k] for r in rows])),
                   mean_accB=float(np.mean([r['accB_' + k] for r in rows])))
summary['arms'] = arms
summary['primary_avg_diff_ewc100_minus_ctrl'] = float(arms['ewc100']['mean_avg_diff'])
summary['chance_accB'] = 1.0 / C
out = dict(summary=summary, rows=rows)

here = pathlib.Path(__file__).resolve().parent
(here / 'result.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
print(json.dumps(summary, indent=2))
