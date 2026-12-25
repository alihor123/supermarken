class EmailNotices:
    def __init__(self, send):
        self._send = send

    def send_ready(self, name, email, phone, number):
        self._send(email, f"{name}, order {number} is ready")


class SmsNotices:
    def __init__(self, send):
        self._send = send

    def notify(self, phone, number, name, email):
        self._send(phone, f"{name}: pickup {number} is ready")


class PickupReminders:
    def __init__(self, email_notices, sms_notices):
        self._email_notices = email_notices
        self._sms_notices = sms_notices

    def notify(self, order, channel):
        if order.status != "ready":
            raise ValueError("Order is not ready")
        if channel == "sms":
            self._sms_notices.notify(order.phone, order.number, order.name, order.email)
        elif channel == "email":
            self._email_notices.send_ready(order.name, order.email, order.phone, order.number)
        else:
            raise ValueError("Unknown notification channel")
