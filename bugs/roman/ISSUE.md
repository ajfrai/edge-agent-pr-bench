# `roman_to_int` ignores the subtractive rule

`bugs/roman/solution.py` simply sums the digit values, so:

- `"IV"` returns `6` (1 + 5) but should be `4`
- `"IX"` returns `11` but should be `9`
- `"MCMXCIV"` returns `2014` but should be `1994`

## Repro

```bash
cd bugs/roman
pytest test_solution.py -v
```

`test_subtractive_iv`, `test_subtractive_ix`, and `test_complex` all fail.

## Expected

Walk the string and, whenever the current digit's value is less than the next one, subtract instead of add (or, equivalently, add the next digit minus twice the current). Fix `bugs/roman/solution.py` so the full test suite passes.
