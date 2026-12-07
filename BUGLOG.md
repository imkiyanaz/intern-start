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

## Task 01.4.BUG - Debug Lab

### Bug 1: Incorrect gitignore

- Problem: .env and .venv were added to Git.
- Cause: The ignore rules were incorrect.
- Fix: Corrected the rules in .gitignore.
- Result: Sensitive and unnecessary files are ignored.

### Bug 2: Incorrect staging order

- Problem: Unwanted files were staged.
- Cause: git add ran before creating .gitignore.
- Fix: Created .gitignore before git add.
- Result: Unwanted files are not staged.

### Bug 3: Commit message

- Problem: Commit failed when the message contained spaces.
- Cause: $msg was not quoted.
- Fix: Changed $msg to "$msg".
- Result: Commit works with multi-word messages.

### Bug 4: Wrong branch

- Problem: Push failed.
- Cause: The script used master instead of main.
- Fix: Changed master to main.
- Result: Push works correctly.

### Bug 5: Incorrect error handling

- Problem: The script printed saved even after an error.
- Cause: The script did not stop when a command failed.
- Fix: Added set -euo pipefail.
- Result: The script stops when an error occurs.

### Test Results

- Before fixing: Four FAIL messages.
- After fixing: No FAIL messages.
- Commit and push worked correctly.
- Push failure test: Exit code 128.
- The saved message was not displayed after failure.

## Day 5 - Cafe Bill Debug Lab

### Bug 1: Host name
- Symptom: The host name had extra spaces and lowercase letters.
- Root cause: The result of strip() and title() was not saved.
- Fix: Assigned the cleaned name back to host.

### Bug 2: Share calculation
- Symptom: Each person paid too much.
- Root cause: Division happened before addition.
- Fix: Added parentheses around bill + tip.

### Bug 3: Rounding
- Symptom: The amount was rounded down instead of up.
- Root cause: Floor division was used.
- Fix: Used math.ceil() to round up to the nearest 1000.

### Bug 4: Initials
- Symptom: Incorrect initials were displayed.
- Root cause: The first and last characters were selected instead of the first letters of the words.
- Fix: Used split() and selected the first letter of the first and last words.

### Test results
- Golden output test: Passed.
- Single-word name test: Passed.
- Collected amount is not less than Total in both tests.
- Temporary debug prints removed.