# `rotate` goes the wrong direction and doesn't wrap when k > len(lst)

`bugs/rotate_list/solution.py` is supposed to rotate RIGHT by `k` positions, and `k` may be larger than `len(lst)` (in which case it should wrap modulo `n`). Two bugs:

1. **Direction is wrong**: `rotate([1, 2, 3, 4, 5], 2)` currently returns `[3, 4, 5, 1, 2]` (left-rotate) but should return `[4, 5, 1, 2, 3]`.
2. **No wrap**: `rotate([1, 2, 3], 5)` currently raises an `IndexError`-like result or returns garbage instead of `[2, 3, 1]` (because `5 % 3 == 2`, then a right-rotation by 2).

## Repro

```bash
cd bugs/rotate_list
pytest test_solution.py -v
```

## Expected

```python
k = k % len(lst)
return lst[-k:] + lst[:-k]   # or any equivalent right-rotation
```

Negative `k` should still left-rotate (Python's modulo handles that correctly). Fix `bugs/rotate_list/solution.py` so the full test suite passes.
