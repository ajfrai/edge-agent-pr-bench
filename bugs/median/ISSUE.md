# `median` returns the upper element instead of averaging for even-length lists

`bugs/median/solution.py` advertises in its docstring that even-length lists should be handled by averaging the two middle values. The implementation just returns `s[len(s) // 2]`, which is wrong:

- `median([1, 2, 3, 4])` returns `3` but should return `2.5`
- `median([10, 1, 5, 2])` returns `5` but should return `3.5`

## Repro

```bash
cd bugs/median
pytest test_solution.py -v
```

`test_even_length` and `test_unsorted` fail.

## Expected

When `len(values)` is even, return `(s[mid - 1] + s[mid]) / 2`. Otherwise keep the current odd-length behavior. Fix `bugs/median/solution.py` so the full test suite passes.
