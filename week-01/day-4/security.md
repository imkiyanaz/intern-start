# Security

If we commit a secret, it stays in the Git history.
Deleting it in the next commit is not enough.
Someone can still find it in older commits.
We should revoke the old key and create a new one.
We should use .gitignore to protect sensitive files.

## Git check-ignore

.gitignore:1:.env    week-01/day-4/.env