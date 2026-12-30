"""Small, deterministic teaching example for AI-DLC construction."""
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def _amount(value, label):
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValueError(f"{label} must be a valid number") from None
    if not result.is_finite():
        raise ValueError(f"{label} must be finite")
    return result


def calculate_total(subtotal, discount_percent=0, delivery_fee=0):
    """Discount subtotal, then add delivery fee; return 2-decimal Decimal."""
    subtotal = _amount(subtotal, "subtotal")
    discount = _amount(discount_percent, "discount_percent")
    fee = _amount(delivery_fee, "delivery_fee")
    if subtotal < 0 or fee < 0:
        raise ValueError("subtotal and delivery_fee cannot be negative")
    if not 0 <= discount <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return (subtotal * (Decimal("1") - discount / Decimal("100")) + fee).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


if __name__ == "__main__":
    print("Example order total:", calculate_total("100.00", "10", "5.00"))
