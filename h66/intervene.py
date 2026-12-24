import json, pathlib
import numpy as np

D = 20; H = 32; C = 5
LR = 0.1
STEPS = 300
SEEDS = 30
THETAS = [65.0, 70.0, 75.0, 80.0, 85.0]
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

dirs_A = [np.eye(D)[k] * 3.0 for k in range(C)]

def dirs_b(theta_deg):
    th = np.deg2rad(theta_deg)
    return [3.0 * (np.cos(th) * np.eye(D)[k] + np.sin(th) * np.eye(D)[(k + 1) % C]) for k in range(C)]

results = {f'{t:g}': [] for t in THETAS}
for seed in range(SEEDS):
    for theta in THETAS:
        rng = np.random.default_rng(seed)
        Xa, ya, Xat, yat = make_task(rng, dirs_A)
        Xb, yb, Xbt, ybt = make_task(rng, dirs_b(theta))
        W1, b1, W2, b2 = init(rng)
        W1, b1, W2, b2 = train(Xa, ya, W1, b1, W2, b2)
        accA_before = acc(Xat, yat, W1, b1, W2, b2)
        snap = (W1.copy(), b1.copy(), W2.copy(), b2.copy())
        fish = fisher(Xa, ya, W1, b1, W2, b2)
        row = dict(seed=seed, theta=theta, accA_before=accA_before)
        for key, mode in (('ctrl', 'ctrl'), ('ewc', 'ewc'), ('reh', 'reh')):
            W1c, b1c, W2c, b2c = train(Xb, yb, W1.copy(), b1.copy(), W2.copy(), b2.copy(),
                                       mode=mode, snap=snap, fish=fish, lam=EWC_LAM, Xa=Xa, ya=ya)
            aA = acc(Xat, yat, W1c, b1c, W2c, b2c)
            aB = acc(Xbt, ybt, W1c, b1c, W2c, b2c)
            row[f'fg_{key}'] = aA - accA_before
            row[f'accA_{key}'] = aA
            row[f'accB_{key}'] = aB
            row[f'avg_{key}'] = (aA + aB) / 2.0
        results[f'{theta:g}'].append(row)

summary = {}
for t in THETAS:
    rows = results[f'{t:g}']
    s = {}
    for key in ('ctrl', 'ewc', 'reh'):
        s[key] = dict(mean_avg=float(np.mean([r[f'avg_{key}'] for r in rows])),
                      mean_fg=float(np.mean([r[f'fg_{key}'] for r in rows])),
                      mean_accA=float(np.mean([r[f'accA_{key}'] for r in rows])),
                      mean_accB=float(np.mean([r[f'accB_{key}'] for r in rows])))
    for key in ('ewc', 'reh'):
        d = np.array([r[f'avg_{key}'] - r['avg_ctrl'] for r in rows])
        s[key]['mean_avg_diff'] = float(d.mean())
        s[key]['n_pos'] = int((d > 0).sum())
    summary[f'{t:g}'] = s

out = dict(summary=summary, rows=results)
here = pathlib.Path(__file__).resolve().parent
(here / 'result.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
print(json.dumps(summary, indent=2))
