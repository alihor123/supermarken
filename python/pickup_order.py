class PickupOrder:
    RESERVED = "reserved"
    READY = "ready"
    CANCELLED = "cancelled"
    COLLECTED = "collected"

    def __init__(self, number, receipt, window, contact):
        self.number = number
        self.receipt = receipt
        self.window = window
        self.contact = contact
        self.status = self.RESERVED

    def mark_ready(self):
        if self.status != self.RESERVED:
            raise ValueError("Only a reserved order can be marked ready")
        self.status = self.READY

    def is_ready(self):
        return self.status == self.READY

    def can_cancel(self):
        return self.status in {self.RESERVED, self.READY}

    def mark_cancelled(self):
        self.status = self.CANCELLED

    def mark_collected(self):
        self.status = self.COLLECTED
