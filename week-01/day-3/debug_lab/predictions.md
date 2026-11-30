# Debug Lab - Predictions

## Test 1

Input: check_version("3.14.0")

- Expected: "ok"
- Predicted actual: NameError
- Reason: Versions are compared as strings, and hnit is undefined.

## Test 2

Input: check_version("3.8.10")

- Expected: "too old (need 3.9+), run: uv python install 3.14"
- Predicted actual: NameError
- Reason: hnit is a typo for hint.

## Test 3

Input: in_virtualenv("/home/sara/proj/.venv", "/usr")

- Expected: True
- Predicted actual: False
- Reason: The comparison operator is incorrect.

## Test 4

Input: in_virtualenv("/usr", "/usr")

- Expected: False
- Predicted actual: True
- Reason: Equal prefixes mean no virtual environment is being used.