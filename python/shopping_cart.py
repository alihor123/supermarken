import math

from model_objects import ProductQuantity, SpecialOfferType, Discount


class ShoppingCart:

    def __init__(self):
        self._items = []
        self._product_quantities = {}

    @property
    def items(self):
        return self._items

    def add_item(self, product):
        self.add_item_quantity(product, 1.0)

    @property
    def product_quantities(self):
        return self._product_quantities

    def add_item_quantity(self, product, quantity):
        self._items.append(ProductQuantity(product, quantity))
        if product in self._product_quantities.keys():
            self._product_quantities[product] = self._product_quantities[product] + quantity
        else:
            self._product_quantities[product] = quantity

    def handle_offers(self, receipt, offers, catalog):
        for product, quantity in self._product_quantities.items():
            if product in offers:
                discount = self._calculate_discount(
                    product, quantity, offers[product], catalog.unit_price(product)
                )
                if discount:
                    receipt.add_discount(discount)

    @staticmethod
    def _calculate_discount(product, quantity, offer, unit_price):
        quantity_as_int = int(quantity)
        if offer.offer_type == SpecialOfferType.THREE_FOR_TWO and quantity_as_int >= 3:
            bundles = math.floor(quantity_as_int / 3)
            total = bundles * 2 * unit_price + quantity_as_int % 3 * unit_price
            return Discount(product, "3 for 2", -(quantity * unit_price - total))
        if offer.offer_type == SpecialOfferType.TWO_FOR_AMOUNT and quantity_as_int >= 2:
            total = offer.terms.total_for(quantity_as_int / 2) + quantity_as_int % 2 * unit_price
            return Discount(product, f"2 for {offer.terms.price}", -(unit_price * quantity - total))
        if offer.offer_type == SpecialOfferType.TEN_PERCENT_DISCOUNT:
            return Discount(
                product, f"{offer.terms.percent}% off",
                offer.terms.adjustment_for(quantity, unit_price),
            )
        if offer.offer_type == SpecialOfferType.FIVE_FOR_AMOUNT and quantity_as_int >= 5:
            bundles = math.floor(quantity_as_int / 5)
            total = offer.terms.total_for(bundles) + quantity_as_int % 5 * unit_price
            return Discount(product, f"5 for {offer.terms.price}", -(unit_price * quantity - total))
        return None
