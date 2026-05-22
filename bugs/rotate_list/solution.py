def rotate(lst, k):
    """Rotate list to the RIGHT by k positions.

    rotate([1, 2, 3, 4, 5], 2) -> [4, 5, 1, 2, 3]

    k may be larger than len(lst) (must wrap with k % n).
    Negative k rotates LEFT.
    """
    n = len(lst)
    if n == 0:
        return []
    return lst[k:] + lst[:k]
