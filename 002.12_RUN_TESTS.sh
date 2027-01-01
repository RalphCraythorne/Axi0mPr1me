#!/usr/bin/env bash
# Item 002.12 - run the full test suite on Ubuntu/Linux.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="$root/src" PYTHONDONTWRITEBYTECODE=1
cd "$root"
python3 -B -m unittest discover -s tests -p "test_*.py" -v
python3 -B tests/run_and_receipt_009_07.py --environment "OWNER_LINUX_RUN"
