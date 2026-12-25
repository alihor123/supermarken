from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class PickupWindow:
    store_code: str
    starts_at: datetime
    ends_at: datetime


class PickupSlots:
    def __init__(self):
        self._reserved = set()

    def reserve(self, window):
        if window.ends_at <= window.starts_at:
            raise ValueError("Pickup must end after it starts")
        for reserved in self._reserved:
            if (
                reserved.store_code == window.store_code
                and reserved.starts_at < window.ends_at
                and window.starts_at < reserved.ends_at
            ):
                raise ValueError("Pickup slot is occupied")
        self._reserved.add(window)

    def release(self, window):
        self._reserved.remove(window)


def parse_pickup_window(store_code, starts_at, ends_at):
    return PickupWindow(store_code, datetime.fromisoformat(starts_at), datetime.fromisoformat(ends_at))
