#!/usr/bin/env bash

git rm -rq --cached .
rm -f .gitignore

msg="docs(week-01): add day-4 notes"

bash week-01/day-4/debug_lab/save_day.sh 01 4 "$msg"

if ! git check-ignore -q .env; then
    echo "FAIL: env is not ignored"
fi

if git ls-files --cached | grep -q '\.venv/'; then
    echo "FAIL: venv is staged"
fi

if [ "$(git log -1 --format=%s 2>/dev/null)" != "$msg" ]; then
    echo "FAIL: commit message is incorrect"
fi

if [ -z "$(git ls-remote origin main)" ]; then
    echo "FAIL: push did not work"
fi