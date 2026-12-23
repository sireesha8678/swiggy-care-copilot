
def format_currency(amount):
    return f"₹{amount:,.2f}"


def calculate_average(values):
    if not values:
        return 0

    return sum(values) / len(values)
