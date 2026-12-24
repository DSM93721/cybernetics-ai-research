import json, pathlib
import numpy as np

D = 20; H = 32; C = 5
LR = 0.1
STEPS = 300
SEEDS = 30
COMB_LAMS = [1.0, 3.0, 10.0, 30.0, 100.0]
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
    """mutates the arrays passed in; callers pass copies per arm."""
    use_reh = mode in ('reh', 'reh_ewc')
    use_ewc = mode in ('ewc', 'reh_ewc')
    if use_reh:
        Xs = np.vstack([X, Xa]); ys = np.hstack([y, ya])
    else:
        Xs = X; ys = y
    N = Xs.shape[0]
    Y = onehot(ys)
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

def arm_defs():
    return ([('ctrl', 'ctrl', 1.0), ('ewc', 'ewc', EWC_LAM), ('reh', 'reh', 1.0)]
            + [(f'comb{lam:g}', 'reh_ewc', lam) for lam in COMB_LAMS])

def run_single(dirs_B, seed):
    rng = np.random.default_rng(seed)
    Xa, ya, Xat, yat = make_task(rng, dirs_A)
    Xb, yb, Xbt, ybt = make_task(rng, dirs_B)
    W1, b1, W2, b2 = init(rng)
    W1, b1, W2, b2 = train(Xa, ya, W1, b1, W2, b2)
    accA_before = acc(Xat, yat, W1, b1, W2, b2)
    snap = (W1.copy(), b1.copy(), W2.copy(), b2.copy())
    fish = fisher(Xa, ya, W1, b1, W2, b2)
    row = dict(seed=seed, accA_before=accA_before)
    for key, mode, lam in arm_defs():
        W1c, b1c, W2c, b2c = train(Xb, yb, W1.copy(), b1.copy(), W2.copy(), b2.copy(),
                                   mode=mode, snap=snap, fish=fish, lam=lam, Xa=Xa, ya=ya)
        aA = acc(Xat, yat, W1c, b1c, W2c, b2c)
        aB = acc(Xbt, ybt, W1c, b1c, W2c, b2c)
        row[f'fg_{key}'] = aA - accA_before
        row[f'accA_{key}'] = aA
        row[f'accB_{key}'] = aB
        row[f'avg_{key}'] = (aA + aB) / 2.0
    return row

# ---- dual-head (H60) ----
def init_dual(rng):
    W1 = rng.normal(0, 0.3, (D, H)); b1 = np.zeros(H)
    W2A = rng.normal(0, 0.3, (H, C)); b2A = np.zeros(C)
    W2B = rng.normal(0, 0.3, (H, C)); b2B = np.zeros(C)
    return W1, b1, W2A, b2A, W2B, b2B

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

def run_dual(seed):
    rng = np.random.default_rng(seed)
    Xa, ya, Xat, yat = make_task(rng, dirs_A)
    Xb, yb, Xbt, ybt = make_task(rng, dirs_B_cyc)
    W1, b1, W2A, b2A, W2B, b2B = init_dual(rng)
    W1, b1, W2A, b2A = train_head(Xa, ya, W1, b1, W2A, b2A)
    accA_before = acc(Xat, yat, W1, b1, W2A, b2A)
    snap = (W1.copy(), b1.copy())
    fish = fisher_shared(Xa, ya, W1, b1, W2A, b2A)
    row = dict(seed=seed, accA_before=accA_before)
    arms = [('ctrl', 'ctrl', 1.0), ('reh', 'reh', 1.0),
            ('ewc1', 'ewc', 1.0), ('ewc10', 'ewc', 10.0), ('ewc100', 'ewc', 100.0),
            ('comb1', 'reh_ewc', 1.0), ('comb10', 'reh_ewc', 10.0), ('comb100', 'reh_ewc', 100.0)]
    for key, mode, lam in arms:
        W1c, b1c, W2Bc, b2Bc = train_B(Xb, yb, W1.copy(), b1.copy(), W2A.copy(), b2A.copy(),
                                       W2B.copy(), b2B.copy(), mode=mode, snap=snap, fish=fish, lam=lam, Xa=Xa, ya=ya)
        aA = acc(Xat, yat, W1c, b1c, W2A, b2A)
        aB = acc(Xbt, ybt, W1c, b1c, W2Bc, b2Bc)
        row[f'fg_{key}'] = aA - accA_before
        row[f'accA_{key}'] = aA
        row[f'accB_{key}'] = aB
        row[f'avg_{key}'] = (aA + aB) / 2.0
    return row

dirs_A = [np.eye(D)[k] * 3.0 for k in range(C)]
dirs_B_cyc = [np.eye(D)[(k + 1) % C] * 3.0 for k in range(C)]
dirs_B_rot = [(np.eye(D)[k] + np.eye(D)[(k + 1) % C]) / np.sqrt(2.0) * 3.0 for k in range(C)]

cyc = [run_single(dirs_B_cyc, s) for s in range(SEEDS)]
rot = [run_single(dirs_B_rot, s) for s in range(SEEDS)]
dual = [run_dual(s) for s in range(SEEDS)]

def summarize(rows, arm_names, avg=True):
    out = {}
    avg_c = np.array([r['avg_ctrl'] for r in rows])
    fg_c = np.array([r['fg_ctrl'] for r in rows])
    for k in arm_names:
        if k == 'ctrl':
            continue
        d = np.array([r[f'avg_{k}'] for r in rows]) - avg_c
        R = np.array([r[f'fg_{k}'] for r in rows]) - fg_c
        out[k] = dict(
            mean_avg=float(np.mean([r[f'avg_{k}'] for r in rows])),
            mean_avg_diff=float(d.mean()),
            avg_n_pos=int((d > 0).sum()),
            mean_fg=float(np.mean([r[f'fg_{k}'] for r in rows])),
            mean_reduction=float(R.mean()),
            n_pos=int((R > 0).sum()),
            mean_accA=float(np.mean([r[f'accA_{k}'] for r in rows])),
            mean_accB=float(np.mean([r[f'accB_{k}'] for r in rows])),
        )
    return out

single_names = ['ctrl', 'ewc', 'reh'] + [f'comb{lam:g}' for lam in COMB_LAMS]
dual_names = ['ctrl', 'reh', 'ewc1', 'ewc10', 'ewc100', 'comb1', 'comb10', 'comb100']
summary = dict(
    seeds=SEEDS,
    avgA_before=float(np.mean([r['accA_before'] for r in cyc])),
    cyclic=summarize(cyc, single_names),
    rotated=summarize(rot, single_names),
    dual=summarize(dual, dual_names),
)
# key contrasts
summary['H59_cyclic_avgdiff_ewc_minus_ctrl'] = summary['cyclic']['ewc']['mean_avg_diff']
summary['H61_rotated_avgdiff_ewc_minus_ctrl'] = summary['rotated']['ewc']['mean_avg_diff']
summary['H58_cyclic_fg_comb100_minus_ewc'] = float(np.mean([r['fg_comb100'] - r['fg_ewc'] for r in cyc]))
summary['H60_dual_avgdiff_ewc100_minus_ctrl'] = summary['dual']['ewc100']['mean_avg_diff']
summary['H60_dual_avgdiff_reh_minus_ctrl'] = summary['dual']['reh']['mean_avg_diff']

out = dict(summary=summary, rows=dict(cyclic=cyc, rotated=rot, dual=dual))
here = pathlib.Path(__file__).resolve().parent
(here / 'result.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
print(json.dumps(summary, indent=2))
