"""Small calculator helpers."""


def clamp(value, low, high):
    if value < low:
        return low
    if value > high:
        return high
    return value


def divide(a, b):
    return a / b
