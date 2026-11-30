# BUGLOG

## Task 01.3 - Debug Lab

### Bug 1: Incorrect venv detection

- Problem: The program reported the wrong venv status.
- Cause: prefix and base_prefix were compared using ==.
- Fix: Changed == to !=.
- Result: The venv status is now correct.

### Bug 2: Version comparison

- Problem: Python 3.14.0 was detected as an old version.
- Cause: Versions were compared as strings.
- Fix: Converted version strings to tuples of integers.
- Result: Versions are now compared correctly.

### Bug 3: NameError

- Problem: The program crashed with a NameError.
- Cause: hnit was written instead of hint.
- Fix: Corrected the variable name.
- Result: The old version message works correctly.

### Bug 4: Missing interpreter information

- Problem: Python version and path were not displayed.
- Cause: The f-string was written without print().
- Fix: Added print().
- Result: Interpreter information is now displayed.

## Lesson

- REPL displays the result of an expression automatically.
- In a script, print() is needed to display the result.
- Runtime errors appear when Python executes the
  problematic line.
- Testing different conditions helps find hidden bugs.

## Test Results

- Before fixing: Tests failed.
- After fixing: All tests passed.
- Outside venv: NOT active.
- Inside venv: active.
- VS Code Problems: No warnings or errors.