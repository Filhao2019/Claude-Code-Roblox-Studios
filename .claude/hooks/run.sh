#!/usr/bin/env bash
# Usage: run.sh <hook>. Runs <hook>.py with whichever Python 3 exists. Without one the hook is skipped.
here="$(cd "$(dirname "$0")" && pwd)"
for py in python3 python py; do
  if command -v "$py" >/dev/null 2>&1 && "$py" -c 'import sys; sys.exit(sys.version_info < (3, 8))' >/dev/null 2>&1; then
    exec "$py" "$here/$1.py"
  fi
done
if [ "$1" = "session_start" ]; then echo "Python 3 not found: all studio safety hooks are OFF."; fi
exit 0
