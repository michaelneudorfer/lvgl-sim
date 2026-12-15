#!/bin/bash
# Run an app in the simulator:  ./run.sh            (runs main.py)
#                               ./run.sh other.py
cd "$(dirname "$0")"
for b in "$LVGL_SIM_BIN" lvgl_micropython/build/lvgl_micropy_unix ../build/lvgl_micropy_unix; do
  [ -n "$b" ] && [ -x "$b" ] && exec "$b" "${1:-main.py}"
done
echo "Simulator binary not found - run ./setup.sh first." >&2
exit 1
