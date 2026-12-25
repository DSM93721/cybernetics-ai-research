# research-blackboard — external coordination medium (C06)

- [C06a results](c06a/C06A-RESULTS.md): file-backed prototype with atomic claims, compare-and-swap notes and an append-only cost ledger.
- Code: [blackboard.mjs](c06a/blackboard.mjs), acceptance/concurrency tests [blackboard.test.mjs](c06a/blackboard.test.mjs); shipped default-off row in [dsh-superop](../dsh-superop/docs/BLACKBOARD.md).
- C06b screen v1/v2/v4 natural-language arms were clean; only the no-message lower bound replicated (v3 + 2 repetitions). Do not turn that into a general blackboard efficacy or cost-repeatability claim.
- [C06B-CL01 control-loop result](C06B-CONTROL-LOOP-RESULT.md): original first-cross combined E2E → **REFUTED** (15/16); 8/8 board completions, one alarm/inject/ACK and sidecar coexisted, but alarm measured `65574` at first crossing ≠ frozen final-usage sum `75342`. No rerun; retained.
- [C06B-CL01-02 settled-only result](C06B-CONTROL-LOOP-02-RESULT.md): new pre-registered variant with default-off `tool-control.settledOnly:true` → **SUPPORTED-CONTROL-LOOP-02** in one run (18/18), with independent raw-evidence review. One real `tree.defer` while worker-b was active; after both children ended, emit measured `85113 = 29163 + 27975 + 27975`, inject/ACK step4, sidecar ended flags. Only that variant/run; not a timely circuit breaker or general efficacy claim.
