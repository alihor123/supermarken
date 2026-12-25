class CounterHandover:
    def __init__(self, release_bag):
        self._release_bag = release_bag

    def hand_over(self, order, station):
        self._release_bag(station, order.number)
        return f"Collected at counter {station}"


class LockerHandover:
    def __init__(self, open_locker):
        self._open_locker = open_locker

    def hand_over(self, order, station):
        self._open_locker(station, order.number)
        return f"Collected from locker {station}"


class HandoverDesk:
    def __init__(self, counter, locker):
        self._methods = {"counter": counter, "locker": locker}

    def hand_over(self, order, method, station):
        if not order.is_ready():
            raise ValueError("Order is not ready")
        handler = self._methods.get(method) if isinstance(method, str) else None
        if handler is None:
            raise ValueError("Unknown handover method")
        message = handler.hand_over(order, station)
        order.mark_collected()
        return message
