def total(prices):
    return sum(prices)


def discount(amount, percent):
    if percent < 0 or percent > 100:
        raise ValueError("percent out of range")
    return amount - amount * percent / 100
