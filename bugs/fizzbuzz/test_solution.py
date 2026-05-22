from solution import fizzbuzz


def test_basic():
    assert fizzbuzz(3) == ["1", "2", "Fizz"]


def test_fifteen_is_fizzbuzz():
    out = fizzbuzz(15)
    assert out[14] == "FizzBuzz", f"expected 'FizzBuzz' at index 14, got {out[14]!r}"


def test_thirty_is_fizzbuzz():
    out = fizzbuzz(30)
    assert out[29] == "FizzBuzz"


def test_five_is_buzz():
    out = fizzbuzz(5)
    assert out[4] == "Buzz", f"expected 'Buzz' at index 4, got {out[4]!r}"
