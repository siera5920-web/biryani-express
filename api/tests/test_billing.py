"""Tests for the bill rules. Run them with: pytest"""
import pytest

from app.billing import coupon_discount, delivery_fee, make_bill
from app.menu import BY_ID


def basket(**quantities):
    return [{**BY_ID[name], "qty": qty} for name, qty in quantities.items()]


@pytest.mark.parametrize("lines, food, delivery", [
    (basket(chicken=1, beef=2), 1490, 100),       # just below the line
    (basket(chicken=2, kebab=5), 1500, 0),        # exactly on the line
    (basket(chicken=1, beef=1, kheer=3), 1510, 0),  # just above the line
])
def test_free_delivery_starts_at_1500(lines, food, delivery):
    bill = make_bill(lines)
    assert bill["food"] == food
    assert bill["delivery"] == delivery


def test_coupon_takes_20_percent_off_the_food_only():
    bill = make_bill(basket(family=1), coupon_percent=20)
    assert bill == {"food": 1650, "discount": 330, "delivery": 0, "total": 1320}


def test_a_coupon_above_20_percent_is_refused():
    with pytest.raises(ValueError):
        coupon_discount(1000, 21)


def test_a_small_order_pays_delivery():
    assert delivery_fee(450) == 100
