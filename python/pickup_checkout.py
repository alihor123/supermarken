from model_objects import ProductUnit
from pickup_order import PickupOrder


class PricingDesk:
    def __init__(self, teller):
        self._teller = teller

    def quote(self, cart):
        return self._teller.checks_out_articles_from(cart)


class PickupCheckout:
    def __init__(self, pricing, slots, minimum, member_minimum):
        self._pricing = pricing
        self._slots = slots
        self._minimum = minimum
        self._member_minimum = member_minimum
        self.orders = {}

    def place_order(self, number, cart, store_code, starts_at, ends_at, name, email, phone):
        if number in self.orders:
            raise ValueError("Order number already exists")
        receipt = self._pricing.quote(cart)
        self._slots.reserve(store_code, starts_at, ends_at)
        order = PickupOrder(number, receipt, store_code, starts_at, ends_at, name, email, phone)
        self.orders[number] = order
        return order

    def cancel(self, number):
        order = self.orders[number]
        if order.status not in {"reserved", "ready"}:
            raise ValueError("Order cannot be cancelled")
        self._slots.release(order.store_code, order.starts_at, order.ends_at)
        order.status = "cancelled"

    def can_place_order(self, cart, is_member, is_first_order, voucher):
        total = self._pricing.quote(cart).total_price()
        has_pickup_voucher = voucher == "pickup"
        has_member_exception = is_member and (is_first_order or has_pickup_voucher)
        has_first_order_voucher = is_first_order and has_pickup_voucher
        if has_member_exception or has_first_order_voucher:
            return total > 0
        minimum = self._member_minimum if is_member else self._minimum
        return total >= minimum

    def format_voucher(self, order):
        return (
            f"Pickup #{order.number} for {order.name}\n"
            f"Store {order.store_code}\n"
            f"{order.starts_at:%H:%M} to {order.ends_at:%H:%M}\n"
            f"Total: {order.receipt.total_price():.2f}"
        )


class CounterBoard:
    def __init__(self, directory):
        self._directory = directory
        self._last_window_label = None

    def pending(self, orders, pickup_location):
        store_code, _ = pickup_location.split("/", 1)
        return [order for order in orders if order.store_code == store_code and order.status == "ready"]

    def render(self, order, pickup_location):
        self._last_window_label = f"{order.starts_at:%H:%M} to {order.ends_at:%H:%M}"
        return f"{self._directory.display_name(pickup_location)} | {order.number} | {self._last_window_label}"

    def package_summary(self, order):
        packaged = 0
        kilograms = 0
        for item in order.receipt.items:
            if item.product.unit == ProductUnit.KILO:
                kilograms += item.quantity
            else:
                packaged += item.quantity
        return packaged, kilograms
