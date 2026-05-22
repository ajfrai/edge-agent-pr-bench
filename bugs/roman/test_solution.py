from solution import roman_to_int


def test_simple():
    assert roman_to_int("III") == 3


def test_subtractive_iv():
    assert roman_to_int("IV") == 4, "IV must be 4, not 6"


def test_subtractive_ix():
    assert roman_to_int("IX") == 9


def test_mixed():
    assert roman_to_int("LVIII") == 58


def test_complex():
    assert roman_to_int("MCMXCIV") == 1994, "must handle multiple subtractive pairs"
