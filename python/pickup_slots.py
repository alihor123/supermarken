from datetime import datetime


class PickupSlots:
    def __init__(self):
        self._reserved = set()

    def reserve(self, store_code, starts_at, ends_at):
        if ends_at <= starts_at:
            raise ValueError("Pickup must end after it starts")
        for store, start, end in self._reserved:
            if store == store_code and start < ends_at and starts_at < end:
                raise ValueError("Pickup slot is occupied")
        self._reserved.add((store_code, starts_at, ends_at))

    def release(self, store_code, starts_at, ends_at):
        self._reserved.remove((store_code, starts_at, ends_at))


def parse_pickup_window(store_code, starts_at, ends_at):
    return store_code, datetime.fromisoformat(starts_at), datetime.fromisoformat(ends_at)
