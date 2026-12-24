#!/usr/bin/env bash
set -e

git add -A -- .

if ! git diff --cached --quiet; then
  git commit -m "${1:-更新 skills $(date '+%Y-%m-%d %H:%M:%S')}"
fi

if git rev-parse --verify --quiet '@{upstream}' >/dev/null; then
  git push
else
  git push -u origin HEAD
fi
