def calculate_total(price, quantity):
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")

    if price < 0:
        raise ValueError("Price cannot be negative")

    return price * quantity


