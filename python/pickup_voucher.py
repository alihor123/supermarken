def format_voucher(order):
    return (
        f"Pickup #{order.number} for {order.contact.name}\n"
        f"Store {order.window.store_code}\n"
        f"{order.window.starts_at:%H:%M} to {order.window.ends_at:%H:%M}\n"
        f"Total: {order.receipt.total_price():.2f}"
    )
