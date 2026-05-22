def fizzbuzz(n):
    """Return a list of strings 1..n following classic FizzBuzz rules.

    For each i from 1 to n:
      - multiples of 15 -> "FizzBuzz"
      - multiples of 3  -> "Fizz"
      - multiples of 5  -> "Buzz"
      - everything else -> str(i)
    """
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out
