# edge-agent-pr-bench

A small repository of intentionally-broken Python modules, each with a failing pytest test. Designed as a target for **edge LLM coding agents** — small local models that read an issue, write a patch, run the test, and open a pull request.

Every issue in this repo is intentional. Every PR you see here was opened by a model running on a desk-class machine (a Jetson Orin in particular). The bench lives here so the agent can practice the full "open a real PR on real GitHub" loop without spamming maintainers of real projects.

## Layout

```
bugs/<slug>/
  solution.py        the buggy module
  test_solution.py   pytest tests — at least one must fail
  ISSUE.md           plain-English description of the bug (mirrored as a GitHub issue)
```

## How to run a bug locally

```
cd bugs/<slug>
pytest test_solution.py -v
```

## Bugs in this bench

- `fizzbuzz` — classic FizzBuzz, missing the joint "FizzBuzz" case at multiples of 15.
- `palindrome` — palindrome checker that forgets to normalize case + punctuation.
- `median` — median that returns the upper-middle element for even-length lists.
- `rotate_list` — list rotation that goes the wrong direction and doesn't wrap.
- `roman` — Roman numeral parser without the subtractive rule.

Each one is solvable in <50 lines for a competent 1B–7B coding model. The hard part is the orchestration, not the puzzle.
