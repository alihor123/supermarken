class EmailNotices:
    def __init__(self, send):
        self._send = send

    def send_ready(self, contact, number):
        self._send(contact.email, f"{contact.name}, order {number} is ready")


class SmsNotices:
    def __init__(self, send):
        self._send = send

    def notify(self, number, contact):
        self._send(contact.phone, f"{contact.name}: pickup {number} is ready")


class PickupReminders:
    def __init__(self, email_notices, sms_notices):
        self._email_notices = email_notices
        self._sms_notices = sms_notices

    def notify(self, order, channel):
        if order.status != "ready":
            raise ValueError("Order is not ready")
        if channel == "sms":
            self._sms_notices.notify(order.number, order.contact)
        elif channel == "email":
            self._email_notices.send_ready(order.contact, order.number)
        else:
            raise ValueError("Unknown notification channel")
