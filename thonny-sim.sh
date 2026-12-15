#!/bin/bash
# Interpreter for Thonny's "MicroPython (SSH)" mode: starts the LVGL simulator
# REPL in this folder (so `import board` works) with the WSLg display set,
# which an SSH session doesn't have by itself.
export DISPLAY=:0 WAYLAND_DISPLAY=wayland-0 XDG_RUNTIME_DIR=/mnt/wslg/runtime-dir
cd "$(dirname "$(readlink -f "$0")")"
for b in "$LVGL_SIM_BIN" lvgl_micropython/build/lvgl_micropy_unix ../build/lvgl_micropy_unix; do
  [ -n "$b" ] && [ -x "$b" ] && exec "$b" "$@"
done
echo "Simulator binary not found - run ./setup.sh first." >&2
exit 1
