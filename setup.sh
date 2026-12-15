#!/bin/bash
# One-time setup: installs build deps, clones lvgl_micropython (pinned) and
# builds the SDL simulator binary into ./lvgl_micropython/build/.
set -e
cd "$(dirname "$0")"
UPSTREAM=https://github.com/lvgl-micropython/lvgl_micropython
COMMIT=d2d26467fa4cb9e99e569d899709043d086f7a6f   # known-good (LVGL 9.4, MicroPython 1.27)

sudo apt-get update
sudo apt-get install -y git python3 python3-venv build-essential libffi-dev pkg-config cmake ninja-build \
  libasound2-dev libpulse-dev libaudio-dev libjack-dev libsndio-dev libx11-dev libxext-dev \
  libxrandr-dev libxcursor-dev libxfixes-dev libxi-dev libxss-dev libxkbcommon-dev libdrm-dev \
  libgbm-dev libgl1-mesa-dev libgles2-mesa-dev libegl1-mesa-dev libdbus-1-dev libibus-1.0-dev \
  libudev-dev fcitx-libs-dev libpipewire-0.3-dev libwayland-dev libdecor-0-dev

if [ ! -d lvgl_micropython ]; then
  git clone "$UPSTREAM" lvgl_micropython
  git -C lvgl_micropython checkout "$COMMIT"
fi
cd lvgl_micropython
python3 make.py unix DISPLAY=sdl_display INDEV=sdl_pointer
echo
echo "Done. Run an app with:  ./run.sh hello.py"
