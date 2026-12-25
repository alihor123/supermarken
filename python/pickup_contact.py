from dataclasses import dataclass


@dataclass(frozen=True)
class PickupContact:
    name: str
    email: str
    phone: str
