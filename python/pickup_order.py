class PickupOrder:
    def __init__(self, number, receipt, store_code, starts_at, ends_at, name, email, phone):
        self.number = number
        self.receipt = receipt
        self.store_code = store_code
        self.starts_at = starts_at
        self.ends_at = ends_at
        self.name = name
        self.email = email
        self.phone = phone
        self.status = "reserved"

    def mark_ready(self):
        if self.status != "reserved":
            raise ValueError("Only a reserved order can be marked ready")
        self.status = "ready"
