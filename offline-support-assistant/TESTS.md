# Manual Test Results

## Test Environment

- Operating system: macOS
- Python version: 3.13.9
- Editor: Visual Studio Code
- Testing method: Manual terminal testing

## Required Tests

| ID | Test | Input | Expected Result | Actual Result | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Startup commands | python3 main.py | Display available commands | Commands displayed | PASS |
| 2 | Successful FAQ search | help git commit | Return FAQ #1 | Correct question and answer displayed | PASS |
| 3 | Case and whitespace | HELP GIT COMMIT with surrounding spaces | Return the same FAQ | FAQ #1 displayed | PASS |
| 4 | Unsuccessful search | help unknown123 | Display no-result message | Message displayed | PASS |
| 5 | Missing search argument | help | Display usage instructions | Usage displayed | PASS |
| 6 | Create ticket | report with valid title and description | Create ticket with unique ID | Ticket created successfully | PASS |
| 7 | Empty ticket fields | Empty title and description | Reject empty input and ask again | Both fields validated | PASS |
| 8 | Existing ticket | status 1 | Display ticket details | Correct details and Open status displayed | PASS |
| 9 | Invalid ticket IDs | status 999, status abc, status | Display appropriate messages without crashing | All invalid inputs handled | PASS |
| 10 | Data persistence | Restart application and create another ticket | Preserve previous tickets and assign next ID | Previous tickets preserved; ticket #4 created | PASS |
| 11 | Command validation | Empty input, ecit, commands | Display guidance and continue running | Guidance displayed without crashing | PASS |
| 12 | File error handling | Missing files and invalid JSON | Handle file errors safely | All file tests passed | PASS |

## Detailed File Tests

File error tests were performed in a temporary directory
to protect the original project data.

| Test | Expected Result | Actual Result | Status |
| --- | --- | --- | --- |
| Missing tickets.json | Start with empty ticket list | Ticket #1 created successfully | PASS |
| Missing faq.json | Display error and stop | Error: faq.json not found. | PASS |
| Invalid FAQ JSON | Display error and stop | Error: Invalid JSON in faq.json. | PASS |
| Invalid ticket JSON | Display error and stop | Error: Invalid JSON in tickets.json. | PASS |
| Preserve invalid files | Do not overwrite corrupted data | Invalid content remained unchanged | PASS |

## Additional Tests

| Test | Input | Actual Result | Status |
| --- | --- | --- | --- |
| Multiple FAQ results | help python | FAQ IDs 5, 6, 7, and 8 displayed in order | PASS |
| Exit command | exit | Goodbye! | PASS |

## Summary

- Required test cases: 12
- Passed: 12
- Failed: 0

The application successfully completed the manual tests.
All original project JSON files remain valid.
