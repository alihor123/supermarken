class CounterHandover:
    def __init__(self, release_bag):
        self._release_bag = release_bag

    def complete(self, order, counter):
        self._release_bag(counter, order.number)
        return f"Collected at counter {counter}"


class LockerHandover:
    def __init__(self, open_locker):
        self._open_locker = open_locker

    def collect(self, locker_number, order_number):
        self._open_locker(locker_number, order_number)
        return f"Collected from locker {locker_number}"


class HandoverDesk:
    def __init__(self, counter, locker):
        self._counter = counter
        self._locker = locker

    def hand_over(self, order, method, station):
        if order.status != "ready":
            raise ValueError("Order is not ready")
        if method == "counter":
            message = self._counter.complete(order, station)
        elif method == "locker":
            message = self._locker.collect(station, order.number)
        else:
            raise ValueError("Unknown handover method")
        order.status = "collected"
        return message


class CollectionService:
    def __init__(self, desk):
        self._desk = desk

    def collect(self, order, method, station):
        return self._desk.hand_over(order, method, station)
