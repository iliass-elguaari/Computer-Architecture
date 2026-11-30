#!/usr/bin/env bash
# Runs the Python tests in every topic folder.
set -e
cd "$(dirname "$0")"
for dir in $(find . -name "test_*.py" -not -path "./.git/*" -exec dirname {} \; | sort -u); do
  echo "== $dir"
  (cd "$dir" && python3 -m unittest -q)
done
