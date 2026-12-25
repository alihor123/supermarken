class PickupOrder:
    def __init__(self, number, receipt, window, name, email, phone):
        self.number = number
        self.receipt = receipt
        self.window = window
        self.name = name
        self.email = email
        self.phone = phone
        self.status = "reserved"

    def mark_ready(self):
        if self.status != "reserved":
            raise ValueError("Only a reserved order can be marked ready")
        self.status = "ready"
