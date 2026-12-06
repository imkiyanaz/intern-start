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