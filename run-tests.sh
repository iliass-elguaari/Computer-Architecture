#!/usr/bin/env bash
# Runs the Python tests and every VHDL testbench (tb_*.vhd) with GHDL.
set -e
cd "$(dirname "$0")"

echo "== Python"
for dir in $(find . -name "test_*.py" -not -path "./.git/*" -exec dirname {} \; | sort -u); do
  (cd "$dir" && python3 -m unittest -q)
done

echo "== VHDL"
for tb in $(find . -name "tb_*.vhd" -not -path "./.git/*" | sort); do
  dir=$(dirname "$tb")
  work=$(mktemp -d)
  name=$(basename "$tb" .vhd)
  # -i imports every file in the folder, -m works out the order and builds the testbench
  ghdl -i --std=08 --workdir="$work" "$dir"/*.vhd
  ghdl -m --std=08 --workdir="$work" "$name"
  ghdl -r --std=08 --workdir="$work" "$name" --assert-level=error
  rm -rf "$work"
done
