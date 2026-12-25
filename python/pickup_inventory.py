class Inventory:
    def __init__(self):
        self._stock = {}

    def put(self, pickup_location, product, quantity):
        store_code, counter = pickup_location.split("/", 1)
        self._stock[store_code, counter, product] = quantity

    def available(self, pickup_location, product):
        store_code, counter = pickup_location.split("/", 1)
        return self._stock.get((store_code, counter, product), 0)


class CounterDirectory:
    def __init__(self, counters):
        self._counters = counters

    def display_name(self, pickup_location):
        store_code, counter = pickup_location.split("/", 1)
        return self._counters[store_code][counter]
