import json, pathlib
import numpy as np

base = pathlib.Path(__file__).resolve().parent.parent
h65 = json.loads((base / 'h65' / 'result.json').read_text(encoding='utf-8'))['summary']
h66 = json.loads((base / 'h66' / 'result.json').read_text(encoding='utf-8'))['summary']

thetas = [0, 30, 45, 60, 65, 70, 75, 80, 85, 90]
h65_keys = {'0', '30', '45', '60', '90'}
h66_keys = {'65', '70', '75', '80', '85'}
data = {}
for t in thetas:
    k = str(t)
    s = h65[k] if k in h65_keys else h66[k]
    ctrl = s['ctrl']['mean_avg']
    ewc_diff = s['ewc']['mean_avg_diff']
    data[t] = (ctrl, ewc_diff)

D = 20; C = 5

def means(theta):
    e = np.eye(D)
    th = np.deg2rad(theta)
    return np.array([3.0 * (np.cos(th) * e[k] + np.sin(th) * e[(k + 1) % C]) for k in range(C)])

rng = np.random.default_rng(0)
n = 20000
rows_out = []
print('theta  cos   agreeA  agreeB  agree  ctrl_err  ewc_gain')
for t in thetas:
    mA = 3.0 * np.eye(D)[:C]
    mB = means(t)
    # sample from A test distribution
    lab = np.repeat(np.arange(C), n // C)
    XA = mA[lab] + rng.normal(size=(n, D))
    predA_on_A = (XA @ mA.T).argmax(1)  # bayes label under A
    predB_on_A = (XA @ mB.T).argmax(1)
    agreeA = float((predA_on_A == predB_on_A).mean())
    # sample from B test distribution
    XB = mB[lab] + rng.normal(size=(n, D))
    predB_on_B = (XB @ mB.T).argmax(1)
    predA_on_B = (XB @ mA.T).argmax(1)
    agreeB = float((predA_on_B == predB_on_B).mean())
    agree = (agreeA + agreeB) / 2
    ctrl, ewc_diff = data[t]
    rows_out.append((t, float(np.cos(np.deg2rad(t))), agree, 1 - ctrl, ewc_diff))
    print(f'{t:5d} {np.cos(np.deg2rad(t)):6.3f} {agreeA:8.3f} {agreeB:8.3f} {agree:6.3f} {1-ctrl:9.3f} {ewc_diff:10.3f}')

arr = np.array(rows_out)
r = arr[:, 2]; cerr = arr[:, 3]; gain = arr[:, 4]; cc = arr[:, 1]
print('\ncorr(ctrl_err, 1-r) =', float(np.corrcoef(cerr, 1 - r)[0, 1]))
print('corr(ctrl_err, 1-cos) =', float(np.corrcoef(cerr, 1 - cc)[0, 1]))
print('corr(gain, r) =', float(np.corrcoef(gain, r)[0, 1]))
coef = np.polyfit(r, gain, 2)
print('quadratic gain ~ r: coeffs', coef.tolist())
if coef[0] != 0:
    print('vertex r =', float(-coef[1] / (2 * coef[0])))
coef2 = np.polyfit(cc, gain, 2)
print('quadratic gain ~ cos: coeffs', coef2.tolist())
if coef2[0] != 0:
    print('vertex cos =', float(-coef2[1] / (2 * coef2[0])))
