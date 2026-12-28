from dataclasses import dataclass
from enum import Enum


class Product:
    def __init__(self, name, unit):
        self.name = name
        self.unit = unit


class ProductQuantity:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity


class ProductUnit(Enum):
    EACH = 1
    KILO = 2


class SpecialOfferType(Enum):
    THREE_FOR_TWO = 1
    TEN_PERCENT_DISCOUNT = 2
    TWO_FOR_AMOUNT = 3
    FIVE_FOR_AMOUNT = 4


@dataclass(frozen=True)
class PercentageDiscount:
    percent: float

    def adjustment_for(self, quantity, unit_price):
        return -quantity * unit_price * self.percent / 100.0


@dataclass(frozen=True)
class BundlePrice:
    price: float

    def total_for(self, bundles):
        return self.price * bundles


class Offer:
    def __init__(self, offer_type, product, argument):
        self.offer_type = offer_type
        self.product = product
        if offer_type == SpecialOfferType.TEN_PERCENT_DISCOUNT:
            self.terms = PercentageDiscount(argument)
        elif offer_type in (SpecialOfferType.TWO_FOR_AMOUNT, SpecialOfferType.FIVE_FOR_AMOUNT):
            self.terms = BundlePrice(argument)
        else:
            # Three for two needs no extra price or percentage.
            self.terms = None


class Discount:
    def __init__(self, product, description, discount_amount):
        self.product = product
        self.description = description
        self.discount_amount = discount_amount
