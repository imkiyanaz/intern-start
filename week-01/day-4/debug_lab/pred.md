# Task 01.4.PRED

## Snippet 1

Expected output:

v1
 M a.txt

I think Git will commit v1 because it was staged
before the file was changed to v2.
The new version will remain unstaged.

## Snippet 2

Expected output:

A  .env
 M a.txt
?? .gitignore
exit: 1

I think .env will still be staged because it was
added before creating .gitignore.
Gitignore does not affect already tracked files.

## Snippet 3

Expected output:

2
2
D  .env
 M a.txt

I think amend will change the last commit without
increasing the number of commits.
Git rm --cached will remove .env from Git
but keep it on the computer.


## Actual Results

### Snippet 1

The commit contains v1, not v2.
The working file is modified.

### Snippet 2

The .env file is still staged.
The exit code is 1.
The .gitignore file is untracked.

### Snippet 3

The commit count is 2 before and after amend.

Final status:

D  .env
 M a.txt
?? .gitignore

The .env file is removed from the index
but remains on the computer.
It still exists in the commit history.