from solution import is_palindrome


def test_lowercase():
    assert is_palindrome("racecar") is True


def test_mixed_case():
    assert is_palindrome("RaceCar") is True, "should be case-insensitive"


def test_with_punctuation():
    assert is_palindrome("A man, a plan, a canal: Panama") is True, \
        "should ignore non-alphanumeric characters"


def test_not_palindrome():
    assert is_palindrome("hello") is False


def test_empty_string():
    assert is_palindrome("") is True
