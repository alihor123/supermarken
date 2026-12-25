from dataclasses import dataclass


@dataclass(frozen=True)
class PickupLocation:
    store_code: str
    counter: str

    @classmethod
    def parse(cls, value):
        store_code, counter = value.split("/", 1)
        return cls(store_code, counter)


class Inventory:
    def __init__(self):
        self._stock = {}

    def put(self, location, product, quantity):
        self._stock[location, product] = quantity

    def available(self, location, product):
        return self._stock.get((location, product), 0)


class CounterDirectory:
    def __init__(self, counters):
        self._counters = counters

    def display_name(self, location):
        return self._counters[location.store_code][location.counter]
