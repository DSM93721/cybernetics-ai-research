"""云杉速运计费规则引擎 · 区域版（待审计实现）。"""
import math
from decimal import Decimal, ROUND_HALF_UP

BASE_FIRST_KG = 13.0
BASE_EXTRA_PRICE = 2.5
MEMBER_RATE = {"none": 0.0, "silver": 0.05, "gold": 0.11, "platinum": 0.16}
EXPRESS_FEE = 22.0
ECONOMY_FACTOR = 0.8


def _money(x):
    return float(Decimal(repr(float(x))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def _ceil_units(x, unit):
    return math.ceil(x / unit - 1e-9)


def quote(order):
    weight = float(order["weight_kg"])
    volume = float(order.get("volume_m3", 0.0))
    distance = float(order.get("distance_km", 0.0))
    service = order.get("service", "standard")
    member = order.get("member", "none")
    remote = bool(order.get("remote", False))
    fragile = bool(order.get("fragile", False))
    declared = float(order.get("declared_value", 0.0))
    coupon = order.get("coupon", "none")
    if weight <= 0:
        raise ValueError("WEIGHT_MUST_BE_POSITIVE")
    if volume < 0:
        raise ValueError("VOLUME_MUST_BE_NONNEGATIVE")
    if distance < 0:
        raise ValueError("DISTANCE_MUST_BE_NONNEGATIVE")
    if declared < 0:
        raise ValueError("DECLARED_VALUE_MUST_BE_NONNEGATIVE")
    if service not in ("standard", "express", "economy"):
        raise ValueError("UNKNOWN_SERVICE")
    if member not in MEMBER_RATE:
        raise ValueError("UNKNOWN_MEMBER")
    if coupon not in ("none", "SAVE20", "SAVE50", "FREESHIP"):
        raise ValueError("UNKNOWN_COUPON")

    # L1 计费重量
    volume_factor = 200.0 if service == "economy" else 250.0
    volume_weight = volume * volume_factor
    chargeable = max(0.5, _ceil_units(max(weight, volume_weight), 0.5) * 0.5)

    # L4 / L5 服务资格
    if service == "economy" and distance > 1500:
        raise ValueError("ECONOMY_UNAVAILABLE")
    if service == "economy" and remote:
        raise ValueError("ECONOMY_UNAVAILABLE_REMOTE")

    # L2 基础运费
    if chargeable <= 1.0:
        base_fee = BASE_FIRST_KG
    else:
        base_fee = BASE_FIRST_KG + _ceil_units(chargeable - 1.5, 0.5) * BASE_EXTRA_PRICE

    # L3 距离附加费
    if distance <= 600:
        distance_surcharge = 0.0
    elif distance <= 1200:
        distance_surcharge = base_fee * 0.10
    elif distance <= 2000:
        distance_surcharge = base_fee * 0.25
    else:
        distance_surcharge = base_fee * 0.50

    # L4 运输费
    if service == "economy":
        raw_transport = base_fee * ECONOMY_FACTOR + distance_surcharge
    elif service == "express":
        raw_transport = base_fee + distance_surcharge + EXPRESS_FEE
    else:
        raw_transport = base_fee + distance_surcharge

    # L5 / L6 会员折扣
    if remote:
        discount_rate = 0.0
    else:
        discount_rate = MEMBER_RATE[member]
    transport_fee = raw_transport * (1.0 - discount_rate)

    # L7 超重附加费
    overweight_fee = 0.0
    if chargeable > 30.0:
        overweight_fee = round(chargeable - 30.0 - 1e-9) * 6.0

    # L5 偏远附加费
    remote_fee = 30.0 if remote else 0.0

    # L8 保价费
    insurance_fee = 0.0
    if declared > 0.0:
        insured_base = declared
        if service == "express":
            insured_base = max(declared, 1000.0)
        insurance_fee = max(3.0, insured_base * 0.005)
        if fragile:
            insurance_fee *= 2.0

    # L9 易碎包装费
    packaging_fee = 12.0 if fragile else 0.0

    # L10 优惠券
    coupon_discount = 0.0
    if service != "economy":
        if coupon == "SAVE20":
            if transport_fee >= 100.0:
                coupon_discount = 20.0
        elif coupon == "SAVE50":
            if transport_fee >= 250.0:
                coupon_discount = 50.0
        elif coupon == "FREESHIP":
            coupon_discount = min(transport_fee, 40.0)
    coupon_discount = min(coupon_discount, transport_fee)

    # L11 应付金额
    total = transport_fee + (overweight_fee + remote_fee + insurance_fee + packaging_fee) * (1.0 - discount_rate) - coupon_discount
    payable = max(0.0, _money(total))

    # L12 积分
    points_value = payable
    if member == "platinum":
        points_value *= 2.0
    if service == "express":
        points_value *= 1.5
    points = int(math.floor(points_value + 1e-9))

    # L13 输出
    return {
        "chargeable_kg": chargeable,
        "base_fee": _money(base_fee),
        "distance_surcharge": _money(distance_surcharge),
        "transport_fee": _money(transport_fee),
        "overweight_fee": _money(overweight_fee),
        "remote_fee": _money(remote_fee),
        "insurance_fee": _money(insurance_fee),
        "packaging_fee": _money(packaging_fee),
        "coupon_discount": _money(coupon_discount),
        "payable": payable,
        "points": points,
    }
