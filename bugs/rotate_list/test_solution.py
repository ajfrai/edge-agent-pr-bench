from solution import rotate


def test_basic_right():
    assert rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]


def test_k_larger_than_len():
    assert rotate([1, 2, 3], 5) == [2, 3, 1], "k > n should wrap"


def test_negative_k_is_left_rotate():
    assert rotate([1, 2, 3, 4, 5], -1) == [2, 3, 4, 5, 1]


def test_zero():
    assert rotate([1, 2, 3], 0) == [1, 2, 3]


def test_empty():
    assert rotate([], 3) == []
