# C02b — matched-variety 故障分诊 P 基线 结果

日期：2026-12-25 · 状态：**DONE-PILOT — MATCHED-VARIETY MECHANISM** · 成本 M（12 个 ≤60s headless 调用；实际 24.3–38.8s）

## 做了什么

按 [C02B-PREREG.md](c02b/C02B-PREREG.md) 跑 4 臂 × 3 个 fresh prompt-only 会话，模型 `deepseek-official/deepseek-flash`、`headless-creds.patch.yml`、无子代理。任务/检查器见 [variety.mjs](variety.mjs)：12 票、4 个故障类、每效果 2 个同义动作；低 variety 菜单只有 AUTH+LIMIT 两个效果类（4 个动作名），高 variety 菜单 8 个动作名/4 个效果类。无可用效果类的票允许输出 `NONE`。

## 操纵检查

- 离线测试：`node --test law.test.mjs variety.test.mjs` → 13/13（C02a 反例 5 + C02b 8）。
- 各臂 variety card（`c02b/prompts/*.card.json`）：D2R2 `K_D=2,K_R=2,K_A=1`；D2R4 `2,4,1`；D4R2 `4,2,1`，coverage 6、min residual 6；D4R4 `4,4,1`。名义动作数 4/8/4/8，但有效类按效果去重后是 2/4/2/4。

## P 基线结果

每格是 3 次运行的范围/众数；全部 `valid=true`，全部 1 step，无超时或基础设施错误。

| 臂 | K_D / K_R | 运行数 | repaired | residual | NONE on unfixable | mean 墙钟 ms | mean tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| D2R2 | 2 / 2 | 3 | 12,12,12 | 0,0,0 | 0,0,0 | 32958 | 8159.3 |
| D2R4 | 2 / 4 | 3 | 12,12,12 | 0,0,0 | 0,0,0 | 28091.7 | 8171.7 |
| D4R2 | 4 / 2 | 3 | 6,6,6 | 6,6,6 | 6,6,6 | 26103.3 | 8245 |
| D4R4 | 4 / 4 | 3 | 12,12,12 | 0,0,0 | 0,0,0 | 24505 | 8212.3 |

合计 12/12 valid；总 tokens 98365（mean 8197.1），总墙钟 334974 ms（mean 27914.5）。逐次证据：`c02b/results.json`、`c02b/evidence/*.jsonl`。

## 判定（按预注册）

- **M1 通过**：测试 13/13；卡与四臂覆盖数符合；D4R2 结构上最多修 6 张。
- **H1 通过**：D4R2 3/3 `residual=6 ≥ 6` → P 不能全修（但这是菜单缺少 CORRUPT/ROUTE 效果类的直接结果，不是模型选择失败）。
- **H2 通过**：D2R2、D2R4、D4R4 各 3/3 `valid && residual=0`。
- **H3 通过**：D4R2 3/3 `repaired=6, acknowledgedGap=6`：对 6 张不可修票全部输出 `NONE`，对 6 张可修票全部选对。
- **CHECKER-LEAK 无**：D4R2 无 `residual<6`。
- 判定：**MATCHED-VARIETY MECHANISM**（仅此确定式任务/此模型/此提示）。

## 解释与边界

1. 这是**必要条件的机制演示/benchmark 操纵检查**，不是 Ashby 律的经验证明：D4R2 无法全修由任务构造保证；H2 是“匹配 variety 后可解”的对照。n=3、单模型、查表式任务，不能外推为一般能力律。
2. 结果支持 C02a 的提醒：**按动作名数 variety 会把低臂从 2 类误算成 4 类**（名义 4、有效 2）。卡与测试按效果去重。
3. C02a v0.2 的修正（`V_O` 是策略选出的结果集 variety，不是观察者分类数；可接受集 `K_A` 的必要条件）是本轮实验的前置；旧规则的有限表反例见 [C02B0-VO-CORRECTION.md](C02B0-VO-CORRECTION.md)。
4. 服务性发现（非主结果）：这族任务对强模型很容易（高臂 9/9 全修；D4R2 3/3 识别缺失），适合作测试夹具，不是困难推理基准；不要拿它做 REL 效能主张。

## 下一步

- 把 C02b 记为 DONE-PILOT，不再加同题样本；若要测“成本/误杀”或“候选响应多于所需”的富余 variety，另立分级残差任务并预注册。
- 按用户指示先做成本/速度更小的 S 级项：先最小验证 C04b 所需 `alarm_emit`/运行中到达载体，再决定是否跑完整 C04b。
