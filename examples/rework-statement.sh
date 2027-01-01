#!/bin/sh
# Builds a small pinned history in a temporary directory and prints the priced
# March 2026 statement. Run it from the repository root after cargo build.
# MUDA may name another binary. The history lives outside the repository.
set -eu

MUDA="${MUDA:-$PWD/target/debug/muda}"
RATES="$PWD/examples/rates.json"
work="$(mktemp -d)" || exit 1
trap 'rm -rf "$work"' EXIT
cd "$work"
git init -q ledger
cd ledger
git config commit.gpgsign false
export GIT_AUTHOR_NAME="J. Doe" GIT_AUTHOR_EMAIL="jdoe@example.com"
export GIT_COMMITTER_NAME="J. Doe" GIT_COMMITTER_EMAIL="jdoe@example.com"

commit() {
  # commit DATE SUBJECT [BODY]
  GIT_AUTHOR_DATE="$1T09:00:00+00:00" GIT_COMMITTER_DATE="$1T09:00:00+00:00" \
    git commit -q -am "$2" ${3:+-m "$3"}
}

echo "button" > export.py
echo "total = a + b" > report.py
echo "parser v1" > parser.py
git add .
GIT_AUTHOR_DATE="2026-03-02T09:00:00+00:00" GIT_COMMITTER_DATE="2026-03-02T09:00:00+00:00" \
  git commit -q -m "Add the export button"
first="$(git rev-parse HEAD)"

echo "total = a + b + c" > report.py
commit 2026-03-04 "Count the third column" "Fixes: $first"

echo "no button" > export.py
commit 2026-03-09 'Revert "Add the export button"'

echo "parser v2" > parser.py
commit 2026-03-16 "Write the parser"
echo "parser v3" > parser.py
commit 2026-03-23 "Write the parser"

echo "total = a + b + c + d" > report.py
commit 2026-03-25 "Count the fourth column" "Fixes: 0123456789abcdef0123456789abcdef01234567"

"$MUDA" statement --month 2026-03 --rates "$RATES" .
