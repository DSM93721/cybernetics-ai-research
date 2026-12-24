"""H92: does the hidden-only EWC advantage decay over a longer training horizon?"""

import json
import pathlib
import sys
import time

import numpy as np


HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE))
from h89 import intervene as h  # noqa: E402
from h90 import intervene as h90  # noqa: E402
from h91 import intervene as h91  # noqa: E402
import calibrate_capacity as c  # noqa: E402


SEEDS = list(range(540, 560))
LRS = [0.01, 0.0025, 0.000625]
MASKS = ("all", "hidden", "head")
THETA = h.THETA
LAMBDA = 100.0
TARGET = h.TARGET
burn_in = h.BURN_IN
NA = h.NA
NB = 100
MAX_STEPS = 10000
IND_FISHER = h.IND_FISHER
HIDDEN = h.HIDDEN
h.MAX_STEPS = MAX_STEPS


def run_lr(d, lr):
    c.LR = lr
    assert c.LR == lr
    ctrl, stop, val, crossed = h.train_ctrl_until_val(
        d["xb100"], d["yb100"], d["p"], d["xa_val"], d["y_val"], TARGET
    )
    ca = c.acc(d["xa_test"], d["y_test"], ctrl)
    cb = c.acc(d["xb_test"], d["y_test"], ctrl)
    cv = 0.5 * (ca + cb)
    arm = {
        "lr": lr, "T_B": stop, "crossed": crossed, "val_ctrl_A": val,
        "ctrl_A": ca, "ctrl_B": cb, "ctrl": cv, "ewc": {},
    }
    for mask in MASKS:
        c.LR = lr
        c.STEPS = stop
        c.LAM = LAMBDA
        assert c.LR == lr and c.LAM == LAMBDA
        ewc = h91.train_selective(
            d["xb100"], d["yb100"], d["p"], d["snap"], d["fish"], mask
        )
        ea = c.acc(d["xa_test"], d["y_test"], ewc)
        eb = c.acc(d["xb_test"], d["y_test"], ewc)
        ev = 0.5 * (ea + eb)
        arm["ewc"][mask] = {
            "A": ea, "B": eb, "avg": ev, "G": ev - cv,
            "deltaA": ea - ca, "deltaB": eb - cb,
        }
    return arm


def run_seed(seed):
    d = h90.setup_seed(seed)
    arms = {}
    for lr in LRS:
        arms[str(lr)] = run_lr(d, lr)
    return {"seed": seed, "theta": THETA, "N_B": NB, "accA_before": d["abefore"], "arms": arms}


def main():
    started = time.time()
    rows = []
    checkpoint = HERE / "checkpoint.json"
    for seed in SEEDS:
        row = run_seed(seed)
        rows.append(row)
        checkpoint.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
        pieces = []
        for lr in LRS:
            a = row["arms"][str(lr)]
            dval = a["ewc"]["hidden"]["G"] - a["ewc"]["all"]["G"]
            pieces.append(f"{lr}:T={a['T_B']} D={dval:+.4f}")
        print(f"seed {seed} " + " ".join(pieces) + f" elapsed {time.time()-started:.1f}s", flush=True)
    summary = {"by_lr": {}}
    for lr in LRS:
        lk = str(lr)
        s = {"T_B": float(np.mean([r["arms"][lk]["T_B"] for r in rows])),
             "ctrl_A": float(np.mean([r["arms"][lk]["ctrl_A"] for r in rows])),
             "ctrl_B": float(np.mean([r["arms"][lk]["ctrl_B"] for r in rows])),
             "ctrl": float(np.mean([r["arms"][lk]["ctrl"] for r in rows])),
             "ewc": {}}
        for mask in MASKS:
            s["ewc"][mask] = {
                key: float(np.mean([r["arms"][lk]["ewc"][mask][key] for r in rows]))
                for key in ("A", "B", "avg", "G", "deltaA", "deltaB")
            }
            s["ewc"][mask]["G_values"] = [
                float(r["arms"][lk]["ewc"][mask]["G"]) for r in rows
            ]
        summary["by_lr"][lk] = s
    paired = {}
    for lr in LRS:
        lk = str(lr)
        paired[f"hidden_minus_all_{lk}"] = [
            float(r["arms"][lk]["ewc"]["hidden"]["G"] - r["arms"][lk]["ewc"]["all"]["G"])
            for r in rows
        ]
        paired[f"head_minus_all_{lk}"] = [
            float(r["arms"][lk]["ewc"]["head"]["G"] - r["arms"][lk]["ewc"]["all"]["G"])
            for r in rows
        ]
        paired[f"T_B_{lk}"] = [int(r["arms"][lk]["T_B"]) for r in rows]
        paired[f"censored_{lk}"] = [
            r["seed"] for r in rows if not r["arms"][lk]["crossed"]
        ]
    paired["D_short_minus_D_long"] = [
        float(a - b) for a, b in zip(
            paired["hidden_minus_all_0.01"], paired["hidden_minus_all_0.000625"]
        )
    ]
    out = {
        "config": {
            "seeds": SEEDS, "theta": THETA, "N_A": NA, "N_B": NB,
            "lrs": LRS, "target_ctrlA_val": TARGET, "burn_in": burn_in,
            "max_steps": MAX_STEPS, "lambda": LAMBDA, "masks": MASKS,
            "ind_fisher": IND_FISHER, "H": HIDDEN,
        },
        "summary": summary, "paired": paired, "rows": rows,
        "elapsed_seconds": float(time.time() - started),
    }
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
