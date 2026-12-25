class EmailNotices:
    def __init__(self, send):
        self._send = send

    def send_ready(self, contact, number):
        self._send(contact.email, f"{contact.name}, order {number} is ready")


class SmsNotices:
    def __init__(self, send):
        self._send = send

    def send_ready(self, contact, number):
        self._send(contact.phone, f"{contact.name}: pickup {number} is ready")


class PickupReminders:
    def __init__(self, email_notices, sms_notices):
        self._channels = {"email": email_notices, "sms": sms_notices}

    def notify(self, order, channel):
        if not order.is_ready():
            raise ValueError("Order is not ready")
        sender = self._channels.get(channel) if isinstance(channel, str) else None
        if sender is None:
            raise ValueError("Unknown notification channel")
        sender.send_ready(order.contact, order.number)
