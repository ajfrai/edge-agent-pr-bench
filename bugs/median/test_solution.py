from solution import median


def test_odd_length():
    assert median([3, 1, 2]) == 2


def test_even_length():
    assert median([1, 2, 3, 4]) == 2.5, "must average the two middle values for even-length input"


def test_unsorted():
    assert median([10, 1, 5, 2]) == 3.5


def test_single():
    assert median([7]) == 7
