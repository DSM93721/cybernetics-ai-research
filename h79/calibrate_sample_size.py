"""H79 calibration only: vary training-set size at fixed theta=60 (r and U fixed)."""

import json
import pathlib
import sys

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import calibrate_capacity as c  # noqa: E402


def main():
    th = np.deg2rad(60.0)
    e = np.eye(c.D)
    da = [3.0 * e[k] for k in range(c.C)]
    db = [3.0 * (np.cos(th) * e[k] + np.sin(th) * e[(k + 1) % c.C]) for k in range(c.C)]
    rows = []
    for ntr in (5, 10, 25, 50, 100, 200):
        for seed in (0, 1):
            rng = np.random.default_rng(seed)
            xa, ya, xat, yat = c.make_task(rng, da, ntr, 200)
            xb, yb, xbt, ybt = c.make_task(rng, db, ntr, 200)
            p = c.train(xa, ya, c.init(np.random.default_rng(700000 + seed * 1000 + 32), 32))
            a_before = c.acc(xat, yat, p)
            snap = tuple(a.copy() for a in p)
            fish = c.fisher(xa, ya, p)
            row = {"ntr_per_class": ntr, "seed": seed, "accA_before": a_before}
            for mode in ("ctrl", "ewc"):
                out = c.train(xb, yb, p, mode=mode, snap=snap, fish=fish)
                aa = c.acc(xat, yat, out)
                ab = c.acc(xbt, ybt, out)
                row[f"accA_{mode}"] = aa
                row[f"accB_{mode}"] = ab
                row[f"avg_{mode}"] = (aa + ab) / 2.0
            row["gain"] = row["avg_ewc"] - row["avg_ctrl"]
            rows.append(row)
            print(row, flush=True)
    (HERE / "calibration_size.json").write_text(
        json.dumps({"purpose": "calibration only; not H79 evidence", "rows": rows}, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
