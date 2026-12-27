from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class PickupWindow:
    store_code: str
    starts_at: datetime
    ends_at: datetime

    def overlaps(self, other):
        return (
            self.store_code == other.store_code
            and self.starts_at < other.ends_at
            and other.starts_at < self.ends_at
        )


class PickupSlots:
    def __init__(self):
        self._reserved = set()

    def reserve(self, window):
        if window.ends_at <= window.starts_at:
            raise ValueError("Pickup must end after it starts")
        for reserved in self._reserved:
            if reserved.overlaps(window):
                raise ValueError("Pickup slot is occupied")
        self._reserved.add(window)

    def release(self, window):
        self._reserved.remove(window)


def parse_pickup_window(store_code, starts_at, ends_at):
    return PickupWindow(store_code, datetime.fromisoformat(starts_at), datetime.fromisoformat(ends_at))
