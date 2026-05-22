# `is_palindrome` is case-sensitive and choked on punctuation

`bugs/palindrome/solution.py` is supposed to ignore case and non-alphanumeric characters. Right now it does a literal string-reversal comparison, so it incorrectly rejects:

- `"RaceCar"` — mixed case
- `"A man, a plan, a canal: Panama"` — has spaces, commas, and a colon

## Repro

```bash
cd bugs/palindrome
pytest test_solution.py -v
```

Two tests fail: `test_mixed_case` and `test_with_punctuation`.

## Expected

Normalize the input before comparison: keep only alphanumeric characters and lowercase them, then check it equals its reverse. Fix `bugs/palindrome/solution.py` so the full test suite passes.
