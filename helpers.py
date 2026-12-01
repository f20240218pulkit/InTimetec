def parse_price(text):
    price = float(text)

    if price < 0:
        raise ValueError("Price cannot be negative.")

    return price