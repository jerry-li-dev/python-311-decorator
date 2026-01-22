# README

This repository contains the complete Python 3.11+ decorator that ensures only variables of type dict[str, int] are passed to the wrapped function.

## Contents

- `q1_dict_str_int_decorator.py`, `q1_tests.py`

## Q1: Run tests

Requirements:
- Python 3.11+

Run:

```bash
python q1_tests.py
```

Expected output:

`All tests passed.`

## Notes (Q1 assumptions)

- "Whole number values" are interpreted as Python `int`, and `bool` is rejected even though `bool` is a subclass of `int`.
- By default, the decorator validates the first bound argument, which matches the common pattern of `fn(payload: dict[str, int], ...)`.
- If the target argument is not the first parameter, pass `arg_name="..."` to validate a specific named parameter.
