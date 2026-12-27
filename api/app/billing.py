"""The bill rules of Biryani Express.

Every rule here comes from the house rules in docs/HOUSE-RULES.md.
These are plain functions with no web server and no database, so they are easy to test.
"""

DELIVERY_FEE = 100          # rupees
FREE_DELIVERY_FROM = 1500   # food bill in rupees; exactly 1,500 already counts
MAX_COUPON_PERCENT = 20     # a coupon never takes off more than this


def food_bill(lines: list[dict]) -> int:
    """Add up price x quantity for every line of the order."""
    return sum(line["price"] * line["qty"] for line in lines)


def delivery_fee(food: int) -> int:
    """Rs 100, or free when the food bill is Rs 1,500 or more."""
    return 0 if food >= FREE_DELIVERY_FROM else DELIVERY_FEE


def coupon_discount(food: int, percent: int) -> int:
    """Rupees taken off the food bill. Refuses anything outside 0 to 20 percent."""
    if not 0 <= percent <= MAX_COUPON_PERCENT:
        raise ValueError(f"A coupon must be between 0 and {MAX_COUPON_PERCENT} percent")
    return food * percent // 100


def make_bill(lines: list[dict], coupon_percent: int = 0) -> dict:
    """Free delivery is decided on the food bill BEFORE the coupon (house rule 1.5)."""
    food = food_bill(lines)
    discount = coupon_discount(food, coupon_percent)
    delivery = delivery_fee(food)
    return {"food": food, "discount": discount, "delivery": delivery,
            "total": food - discount + delivery}
