from helpers import parse_price

for text in ["12.50", "-5", "0"]:
    try:
        price = parse_price(text)
        print("Accepted:", price)
    except ValueError as error:
        print("Rejected:", error)