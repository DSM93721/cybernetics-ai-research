# 云杉速运计费规则 v1.0（审计对象规格）

本文件是唯一权威规格。`rules.py` 是待审计实现；两者不一致即为缺陷。

## 0. 接口

`rules.quote(order) -> dict`。`order` 字段（未标注必填的均可省略并取缺省）：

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

返回 dict 必含以下 key：
`chargeable_kg`, `base_fee`, `distance_surcharge`, `transport_fee`, `overweight_fee`, `remote_fee`, `insurance_fee`, `packaging_fee`, `coupon_discount`, `payable`, `points`。

## L1 计费重量

- 体积重系数：`standard` / `express` 为 250 kg/m³；`economy` 只对 `distance_km ≤ 1500` 的订单提供，其体积重系数为 200 kg/m³。
- 体积重 = `volume_m3 × 体积重系数`。
- 计费重量 = `max(weight_kg, 体积重)`，**向上**取整到 0.5 kg 的整数倍，且最小为 0.5 kg。
- 输出字段 `chargeable_kg`。

## L2 基础运费

- 计费重量 ≤ 1 kg：`base_fee = 14`。
- 计费重量 > 1 kg：`base_fee = 14 + ceil((chargeable_kg − 1) / 0.5) × 3`。
- 输出字段 `base_fee`。

## L3 距离附加费

以**未折扣**的 `base_fee` 为基数，设距离为 `d`：

- `d ≤ 600`：0；
- `600 < d ≤ 1200`：`base_fee × 10%`；
- `1200 < d ≤ 2000`：`base_fee × 25%`；
- `d > 2000`：`base_fee × 50%`。

输出字段 `distance_surcharge`。

## L4 服务类型与运输费

- `standard`：运输费 = `base_fee + distance_surcharge`。
- `express`：运输费 = `base_fee + distance_surcharge + 25`（加急费 25 元）。
- `economy`：仅对 `d ≤ 1500` 且非偏远订单提供；运输费 = `(base_fee + distance_surcharge) × 0.8`。
- `economy` 且 `d > 1500`：抛出 `ValueError`，消息为 `ECONOMY_UNAVAILABLE`。
- `economy` 且 `remote` 为真：抛出 `ValueError`，消息为 `ECONOMY_UNAVAILABLE_REMOTE`。

## L5 偏远地区

- `remote` 为真：`remote_fee = 30`。
- `remote` 为真：`economy` 不提供（见 L4 的 `ECONOMY_UNAVAILABLE_REMOTE`）。
- `remote` 为真：会员折扣率一律按 0 计（见 L6）。

## L6 会员折扣

- 折扣率：`silver` 5%，`gold` 10%，`platinum` 15%，`none` 0%。
- 折扣**只**作用于 L4 的运输费：`transport_fee = L4 运输费 × (1 − 折扣率)`。
- 不作用于超重附加费、偏远附加费、保价费、包装费。
- `remote` 为真时折扣率为 0（与 L5 一致）。
- 输出字段 `transport_fee`（即会员折后运输费）。

## L7 超重附加费

- `chargeable_kg > 30`：`overweight_fee = ceil(chargeable_kg − 30) × 6`。
- 否则 `overweight_fee = 0`。
- 固定费用，不参与会员折扣。输出字段 `overweight_fee`。

## L8 保价费

- `declared_value ≤ 0`：`insurance_fee = 0`。
- `declared_value > 0`：
  - 计费基数 = `declared_value`；但 `service == "express"` 时计费基数 = `max(declared_value, 1000)`。
  - `insurance_fee = max(3, 计费基数 × 0.5%)`。
  - 若 `fragile` 为真，再乘以 2。
- 固定费用，不参与会员折扣。输出字段 `insurance_fee`。

## L9 易碎包装费

- `fragile` 为真：`packaging_fee = 12`；否则 0。
- 固定费用，不参与会员折扣。输出字段 `packaging_fee`。

## L10 优惠券

- 仅 `service != "economy"` 的订单可用；`economy` 订单的 `coupon_discount = 0`。
- 计算基数为会员折后的 `transport_fee`。
- `SAVE20`：`transport_fee ≥ 100` 时减 20，否则 0。
- `SAVE50`：`transport_fee ≥ 300` 时减 50，否则 0。
- `FREESHIP`：减免 `min(transport_fee, 40)`。
- 任何券的 `coupon_discount` 不得超过 `transport_fee`（即不能把运输费减成负数）。
- 输出字段 `coupon_discount`。

## L11 应付金额

`total = transport_fee + overweight_fee + remote_fee + insurance_fee + packaging_fee − coupon_discount`

`payable = max(0, round_half_up_to_cent(total))`。输出字段 `payable`。

## L12 积分

- 以 `payable` 为基数；`member == "platinum"` 时乘 2；`service == "express"` 时再乘 1.5（两者可同时生效）。
- `points = floor(payable × 上述倍数之积)`，整数。
- 输出字段 `points`。

## L13 舍入

- 所有金额字段（`base_fee`, `distance_surcharge`, `transport_fee`, `overweight_fee`, `remote_fee`, `insurance_fee`, `packaging_fee`, `coupon_discount`, `payable`）在对**最终应付**计算时使用未舍入的中间量，返回时按 ROUND_HALF_UP 四舍五入到分。
- `chargeable_kg` 为 0.5 的倍数，不做金额舍入。
- 参数校验：`weight_kg ≤ 0` 抛 `ValueError("WEIGHT_MUST_BE_POSITIVE")`；负的 `volume_m3` / `distance_km` / `declared_value` 各自抛含 `NONNEGATIVE` 的 `ValueError`；未知 `service` / `member` / `coupon` 抛 `ValueError`。这些校验不属于被审计的偏差范围。
