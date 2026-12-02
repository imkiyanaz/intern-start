# Time Machine

## Git diff

diff --git a/week-01/day-4/story.txt b/week-01/day-4/story.txt
index 7a5a2ee..c1f84ab 100644
--- a/week-01/day-4/story.txt
+++ b/week-01/day-4/story.txt
@@ -1,5 +1,4 @@
 One morning I decided to learn Git.
 I opened my laptop and wrote my first program.
 My program had a few errors.
-I found and fixed them.
 Finally, I saved my progress using Git.
\ No newline at end of file
## Git log

0d4f3ae Finish story
a05778d Add fourth line
626c4d9 Add thirs line
33857c2 Add second line
23d1053 Start story
## Git show

commit 33857c2bc10a0960090a08034a9b11ccc154f60b
Author: Kiyanaz <imkiyanaz@gmail.com>
Date:   Tue Dec 1 21:13:45 2026 -0800

    Add second line

diff --git a/week-01/day-4/story.txt b/week-01/day-4/story.txt
index 64ae43c..f4babfb 100644
--- a/week-01/day-4/story.txt
+++ b/week-01/day-4/story.txt
@@ -1 +1,2 @@
-One morning I decided to learn Git.
\ No newline at end of file
+One morning I decided to learn Git.
+I opened my laptop and wrote my first program.
\ No newline at end of file

## Previous version of story.txt

One morning I decided to learn Git.
I opened my laptop and wrote my first program.

## What I learned

git diff shows changes before staging.

git diff --staged shows staged changes before committing.

git restore restores the file to its staged version.

git log shows the commit history.

git show displays the details of a commit.