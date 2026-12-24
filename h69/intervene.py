import json, pathlib
import numpy as np

D = 20; H = 32; C = 5
LR = 0.1
STEPS = 300
SEEDS = 30
EWC_LAM = 100.0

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

def conf(X, W1, b1, W2, b2):
    _, _, p = fwd(X, W1, b1, W2, b2)
    return p.max(1)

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

def train(X, y, W1, b1, W2, b2, mode='ctrl', snap=None, fish=None, lam=1.0, Xa=None, ya=None):
    use_reh = mode == 'reh'
    use_ewc = mode == 'ewc'
    if use_reh:
        Xs = np.vstack([X, Xa]); ys = np.hstack([y, ya])
    else:
        Xs = X; ys = y
    N = Xs.shape[0]; Y = onehot(ys)
    for _ in range(STEPS):
        a1, z1, p = fwd(Xs, W1, b1, W2, b2)
        dz2 = (p - Y) / N
        dW2 = a1.T @ dz2; db2 = dz2.sum(0)
        da1 = dz2 @ W2.T
        dz1 = da1 * (z1 > 0)
        dW1 = Xs.T @ dz1; db1 = dz1.sum(0)
        if use_ewc:
            W1A, b1A, W2A, b2A = snap
            FW1, Fb1, FW2, Fb2 = fish
            dW1 += (lam * FW1) / (1.0 + lam * FW1) * (W1 - W1A)
            db1 += (lam * Fb1) / (1.0 + lam * Fb1) * (b1 - b1A)
            dW2 += (lam * FW2) / (1.0 + lam * FW2) * (W2 - W2A)
            db2 += (lam * Fb2) / (1.0 + lam * Fb2) * (b2 - b2A)
        W2 -= LR * dW2; b2 -= LR * db2
        W1 -= LR * dW1; b1 -= LR * db1
    return W1, b1, W2, b2

def auroc(pos_scores, neg_scores):
    # AUC: probability that a random positive has higher score than a random negative
    a = np.concatenate([pos_scores, neg_scores])
    order = np.argsort(a, kind='mergesort')
    sa = a[order]
    ranks = np.empty(len(a), float)
    i = 0
    while i < len(a):
        j = i
        while j + 1 < len(a) and sa[j + 1] == sa[i]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        ranks[order[i:j + 1]] = avg
        i = j + 1
    n1 = len(pos_scores); n0 = len(neg_scores)
    r1 = ranks[:n1].sum()
    return float((r1 - n1 * (n1 + 1) / 2.0) / (n1 * n0))

dirs_A = [np.eye(D)[k] * 3.0 for k in range(C)]
dirs_B = [(np.eye(D)[k] + np.eye(D)[(k + 1) % C]) / np.sqrt(2.0) * 3.0 for k in range(C)]
dirs_ood2 = [np.eye(D)[5 + k] * 3.0 for k in range(5)]

rows = []
for seed in range(SEEDS):
    rng = np.random.default_rng(seed)
    Xa, ya, Xat, yat = make_task(rng, dirs_A)
    Xb, yb, Xbt, ybt = make_task(rng, dirs_B)
    W1, b1, W2, b2 = init(rng)
    W1, b1, W2, b2 = train(Xa, ya, W1, b1, W2, b2)
    snap = (W1.copy(), b1.copy(), W2.copy(), b2.copy())
    fish = fisher(Xa, ya, W1, b1, W2, b2)
    rng_ood = np.random.default_rng(seed + 20000)
    X_ood1 = rng_ood.normal(0.0, 1.0, (1000, D))
    X_ood2 = np.vstack([rng_ood.normal(dirs_ood2[k], 1.0, (200, D)) for k in range(5)])
    row = dict(seed=seed)
    for key, mode in (('ctrl', 'ctrl'), ('ewc', 'ewc'), ('reh', 'reh')):
        W1c, b1c, W2c, b2c = train(Xb, yb, W1.copy(), b1.copy(), W2.copy(), b2.copy(),
                                   mode=mode, snap=snap, fish=fish, lam=EWC_LAM, Xa=Xa, ya=ya)
        c_id = conf(Xat, W1c, b1c, W2c, b2c)
        c_o1 = conf(X_ood1, W1c, b1c, W2c, b2c)
        c_o2 = conf(X_ood2, W1c, b1c, W2c, b2c)
        row[f'au1_{key}'] = auroc(c_id, c_o1)
        row[f'au2_{key}'] = auroc(c_id, c_o2)
    rows.append(row)

summary = dict(seeds=SEEDS)
for key in ('ctrl', 'ewc', 'reh'):
    summary[key] = dict(auroc_ood1=float(np.mean([r[f'au1_{key}'] for r in rows])),
                        auroc_ood2=float(np.mean([r[f'au2_{key}'] for r in rows])))
for key in ('ewc', 'reh'):
    d1 = np.array([r[f'au1_{key}'] - r['au1_ctrl'] for r in rows])
    d2 = np.array([r[f'au2_{key}'] - r['au2_ctrl'] for r in rows])
    summary[key + '_diff'] = dict(ood1_gain=float(d1.mean()), ood1_pos=int((d1 > 0).sum()),
                                  ood2_gain=float(d2.mean()), ood2_pos=int((d2 > 0).sum()))

out = dict(summary=summary, rows=rows)
here = pathlib.Path(__file__).resolve().parent
(here / 'result.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
print(json.dumps(summary, indent=2))
