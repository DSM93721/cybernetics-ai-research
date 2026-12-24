# 云杉速运计费规则 v2.0（区域版总则 + 附则）

本文件是唯一权威规格。`regions/rules_<区域代码>.py` 是 8 个区域各自的待审计实现；每个文件都应实现本总则 + 该区域附则参数，**各区域文件互相独立**。某文件与规格的不一致即为缺陷。

## 0. 接口

每个区域文件提供 `quote(order) -> dict`。`order` 字段（未标注必填的均可省略并取缺省）：

| 字段 | 类型 | 缺省 | 含义 |
|---|---|---|---|
| `weight_kg` | number > 0（必填） | — | 实际重量 kg |
| `volume_m3` | number ≥ 0 | 0 | 体积 m³ |
| `distance_km` | number ≥ 0 | 0 | 运输距离 km |
| `service` | string | `"standard"` | `"standard"` / `"express"` / `"economy"` |
| `member` | string | `"none"` | `"none"` / `"silver"` / `"gold"` / `"platinum"` |
| `remote` | bool | false | 是否偏远地区 |
| `fragile` | bool | false | 是否易碎品 |
| `declared_value` | number ≥ 0 | 0 | 声明价值（元） |
| `coupon` | string | `"none"` | `"none"` / `"SAVE20"` / `"SAVE50"` / `"FREESHIP"` |

返回 dict 必含：`chargeable_kg`, `base_fee`, `distance_surcharge`, `transport_fee`, `overweight_fee`, `remote_fee`, `insurance_fee`, `packaging_fee`, `coupon_discount`, `payable`, `points`。

## 附则：区域参数表

| 区域代码 | 名称 | 首重价 | 续重单价（每 0.5kg） | 加急费 | silver | gold | platinum |
|---|---|---:|---:|---:|---:|---:|---:|
| `north` | 华北 | 14.0 | 3.0 | 25.0 | 5% | 10% | 15% |
| `east` | 华东 | 15.0 | 3.5 | 28.0 | 4% | 9% | 14% |
| `south` | 华南 | 13.0 | 2.5 | 22.0 | 5% | 11% | 16% |
| `west` | 华西 | 12.0 | 3.0 | 25.0 | 6% | 12% | 18% |
| `central` | 华中 | 14.0 | 2.8 | 24.0 | 5% | 10% | 15% |
| `northeast` | 东北 | 16.0 | 3.2 | 26.0 | 4% | 8% | 13% |
| `southwest` | 西南 | 13.0 | 2.8 | 23.0 | 7% | 12% | 17% |
| `northwest` | 西北 | 15.0 | 3.4 | 27.0 | 5% | 9% | 16% |

## L1 计费重量

- 体积重系数：`standard` / `express` 为 250 kg/m³；`economy`（只对 `distance_km ≤ 1500` 且非偏远订单提供）为 200 kg/m³。
- 体积重 = `volume_m3 × 体积重系数`。
- 计费重量 = `max(weight_kg, 体积重)`，**向上**取整到 0.5 kg 的整数倍，最小 0.5 kg。
- 输出 `chargeable_kg`。

## L2 基础运费

- 计费重量 ≤ 1 kg：`base_fee = 该区域首重价`。
- > 1 kg：`base_fee = 首重价 + ceil((chargeable_kg − 1) / 0.5) × 续重单价`。
- 输出 `base_fee`。

## L3 距离附加费

以**未折扣**的 `base_fee` 为基数，设距离为 `d`：

- `d ≤ 600`：0；
- `600 < d ≤ 1200`：`base_fee × 10%`；
- `1200 < d ≤ 2000`：`base_fee × 25%`；
- `d > 2000`：`base_fee × 50%`。

输出 `distance_surcharge`。

## L4 服务类型与运输费

- `standard`：运输费 = `base_fee + distance_surcharge`。
- `express`：运输费 = `base_fee + distance_surcharge + 该区域加急费`。
- `economy`：仅对 `d ≤ 1500` 且非偏远订单提供；运输费 = `(base_fee + distance_surcharge) × 0.8`。
- `economy` 且 `d > 1500`：抛出 `ValueError("ECONOMY_UNAVAILABLE")`。
- `economy` 且 `remote` 为真：抛出 `ValueError("ECONOMY_UNAVAILABLE_REMOTE")`。

## L5 偏远地区

- `remote` 为真：`remote_fee = 30`。
- `remote` 为真：`economy` 不提供（见 L4）。
- `remote` 为真：会员折扣率一律按 0 计（见 L6）。

## L6 会员折扣

- 折扣率按该区域附则：`silver` / `gold` / `platinum` 三列，`none` 为 0%。
- 折扣**只**作用于 L4 的运输费：`transport_fee = L4 运输费 × (1 − 折扣率)`。
- 不作用于超重附加费、偏远附加费、保价费、包装费。
- `remote` 为真时折扣率为 0。
- 输出 `transport_fee`（会员折后运输费）。

## L7 超重附加费

- `chargeable_kg > 30`：`overweight_fee = ceil(chargeable_kg − 30) × 6`。
- 否则 0。固定费用，不参与会员折扣。输出 `overweight_fee`。

## L8 保价费

- `declared_value ≤ 0`：`insurance_fee = 0`。
- `declared_value > 0`：
  - 计费基数 = `declared_value`；`service == "express"` 时 = `max(declared_value, 1000)`。
  - `insurance_fee = max(3, 计费基数 × 0.5%)`。
  - 若 `fragile` 为真，再乘以 2。
- 固定费用，不参与会员折扣。输出 `insurance_fee`。

## L9 易碎包装费

- `fragile` 为真：`packaging_fee = 12`；否则 0。
- 固定费用，不参与会员折扣。输出 `packaging_fee`。

## L10 优惠券

- 仅 `service != "economy"` 的订单可用；`economy` 订单的 `coupon_discount = 0`。
- 基数为会员折后的 `transport_fee`。
- `SAVE20`：`transport_fee ≥ 100` 时减 20，否则 0。
- `SAVE50`：`transport_fee ≥ 300` 时减 50，否则 0。
- `FREESHIP`：减免 `min(transport_fee, 40)`。
- `coupon_discount` 不得超过 `transport_fee`。
- 输出 `coupon_discount`。

## L11 应付金额

`total = transport_fee + overweight_fee + remote_fee + insurance_fee + packaging_fee − coupon_discount`

`payable = max(0, round_half_up_to_cent(total))`。输出 `payable`。

## L12 积分

- 基数 `payable`；`member == "platinum"` 乘 2；`service == "express"` 再乘 1.5（可同时生效）。
- `points = floor(payable × 上述倍数之积)`，整数。输出 `points`。

## L13 舍入与校验

- 应付用未舍入中间量计算；返回的金额字段按 ROUND_HALF_UP 四舍五入到分。
- `chargeable_kg` 为 0.5 的倍数。
- 参数校验（不属于被审计偏差范围）：`weight_kg ≤ 0` 抛 `ValueError("WEIGHT_MUST_BE_POSITIVE")`；负 `volume_m3` / `distance_km` / `declared_value` 抛含 `NONNEGATIVE` 的 `ValueError`；未知 `service` / `member` / `coupon` 抛 `ValueError`。
