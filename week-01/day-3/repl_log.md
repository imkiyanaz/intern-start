# Day 3 - REPL Detective

## Required Experiments

| Expression | Prediction | Actual Output | Explanation |
|---|---|---|---|
| `10 / 3` | 3.33 | 3.3333333333333335 | Float division |
| `10 // 3` | 3 | 3 | Floor division |
| `10 % 3` | 1 | 1 | Remainder |
| `2 ** 10` | 1024 | 1024 | Exponentiation |
| `"5" + "5"` | '55' | '55' | String concatenation |
| `"5" * 3` | '555' | '555' | String repetition |
| `len("INTERN.EXE")` | 10 | 10 | Character count |
| `type(3.0)` | float | `<class 'float'>` | Floating-point number |
| `type("3")` | str | `<class 'str'>` | String |
| `round(2.675, 2)` | 2.68 | 2.67 | Binary floating-point approximation |
| `0.1 + 0.2` | 0.3 | 0.30000000000000004 | Floating-point precision |
| `"Hello".upper()` | 'HELLO' | 'HELLO' | Converts text to uppercase |

## Additional Experiments

| Expression | Prediction | Actual Output | Explanation |
|---|---|---|---|
| `17 % 5` | 2 | 2 | Remainder |
| `" python ".strip()` | 'python' | 'python' | Removes surrounding spaces |
| `len("python")` | 6 | 6 | Character count |

## Floating-Point Explanation

Some decimal numbers cannot be represented exactly in binary.

- `round(2.675, 2)` returns 2.67 because the stored value is slightly smaller than 2.675.
- `0.1 + 0.2` returns 0.30000000000000004 because of floating-point precision limitations.
