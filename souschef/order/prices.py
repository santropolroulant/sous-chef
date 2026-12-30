from decimal import Decimal
from typing import Literal

from souschef.member.constants import (
    RATE_TYPE_DEFAULT,
    RATE_TYPE_LOW_INCOME,
    RATE_TYPE_SOLIDARY,
)
from souschef.member.types import RateType

MealSize = Literal["R", "L"]

_MAIN_MEAL_PRICES: dict[MealSize, dict[RateType, Decimal]] = {
    "R": {
        RATE_TYPE_DEFAULT: Decimal("7.00"),
        RATE_TYPE_LOW_INCOME: Decimal("5.00"),
        RATE_TYPE_SOLIDARY: Decimal("3.50"),
    },
    "L": {
        RATE_TYPE_DEFAULT: Decimal("8.00"),
        RATE_TYPE_LOW_INCOME: Decimal("6.00"),
        RATE_TYPE_SOLIDARY: Decimal("4.25"),
    },
}

_SIDE_PRICES: dict[RateType, Decimal] = {
    RATE_TYPE_DEFAULT: Decimal("1.00"),
    RATE_TYPE_LOW_INCOME: Decimal("0.75"),
    RATE_TYPE_SOLIDARY: Decimal("0.50"),
}


def get_main_dish_unit_price(*, rate_type: RateType, size: MealSize) -> Decimal:
    return _MAIN_MEAL_PRICES[size][rate_type]


def get_side_unit_price(*, rate_type: RateType) -> Decimal:
    return _SIDE_PRICES[rate_type]
