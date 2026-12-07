## Task 01.5.B - Time Decomposer

### Test Results

```text
Seconds: 200000
200000 seconds = 2 days, 07:33:20

Seconds: 59
59 seconds = 0 days, 00:00:59

Seconds: 3600
3600 seconds = 0 days, 01:00:00

Seconds: 86400
86400 seconds = 1 days, 00:00:00
```

### Trace Table (200000)

| Line | total | days | rest | hours | minutes | seconds |
|---|---|---|---|---|---|---|
| 1 | 200000 | - | - | - | - | - |
| 2 | 200000 | 2 | 27200 | - | - | - |
| 3 | 200000 | 2 | 2000 | 7 | - | - |
| 4 | 200000 | 2 | 2000 | 7 | 33 | 20 |
| 5 (print) | 200000 | 2 | 2000 | 7 | 33 | 20 |

I used divmod to calculate days, hours, minutes and seconds without using float. I used 02d to display time with two digits.

## Task 01.5.C - Text Lab

This program takes a sentence from the user and
displays its text statistics.

### Persian Text Test

Input: من پایتون یاد می گیرم

- Characters with spaces: 21
- Characters without spaces: 17
- Word count: 5
- First word: من
- Last word: گیرم

### Observations

- The program works with Persian text without crashing.
- The upper() method does not change Persian letters
  because they do not have uppercase or lowercase forms.
- Reversing the sentence works correctly.
- The slug contains underscores instead of spaces.
- The Python check returns False because the word
  is written in Persian, not English.