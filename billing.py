"""Billing rules for a small shop counter."""

DISCOUNT_ABOVE = 1000
DISCOUNT_RATE = 0.10


def make_bill(items):
    """items is a list of (name, price, quantity) tuples."""
    total = 0
    for _, price, quantity in items:
        total += price * quantity
    discount = total * DISCOUNT_RATE if total > DISCOUNT_ABOVE else 0
    return {"total": total, "discount": discount, "payable": total - discount}


def format_receipt(items):
    bill = make_bill(items)
    lines = [f"{'Item':<16}{'Qty':>4}{'Amount':>12}", "-" * 32]
    for name, price, quantity in items:
        lines.append(f"{name[:16]:<16}{quantity:>4}{price * quantity:>12.2f}")
    lines.append("-" * 32)
    lines.append(f"{'Total':<20}{bill['total']:>12.2f}")
    lines.append(f"{'Discount':<20}{bill['discount']:>12.2f}")
    lines.append(f"{'Payable':<20}{bill['payable']:>12.2f}")
    return "\n".join(lines)


def electricity_bill(units):
    """Slab rates: first 100 at 3, next 100 at 5, the rest at 8."""
    amount, remaining = 0, units
    for floor, rate in ((200, 8), (100, 5), (0, 3)):
        if remaining > floor:
            amount += (remaining - floor) * rate
            remaining = floor
    return amount
