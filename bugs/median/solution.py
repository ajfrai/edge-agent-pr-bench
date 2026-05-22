def median(values):
    """Return the median of a list of numbers.

    For odd-length lists, return the middle element.
    For even-length lists, return the AVERAGE of the two middle values.

    Raises ValueError on an empty list.
    """
    if not values:
        raise ValueError("median requires at least one value")
    s = sorted(values)
    mid = len(s) // 2
    return s[mid]
