# `fizzbuzz(15)` returns `"Fizz"` instead of `"FizzBuzz"`

`bugs/fizzbuzz/solution.py` is supposed to follow standard FizzBuzz rules: multiples of 15 should produce the string `"FizzBuzz"`. Right now it returns `"Fizz"` for any multiple of 3, so 15, 30, 45, … all come out wrong.

## Repro

```bash
cd bugs/fizzbuzz
pytest test_solution.py -v
```

`test_fifteen_is_fizzbuzz` fails with:

```
AssertionError: expected 'FizzBuzz' at index 14, got 'Fizz'
```

## Expected

For any `i` divisible by both 3 and 5, the output should be `"FizzBuzz"`. Fix `bugs/fizzbuzz/solution.py` so the full test suite passes.
