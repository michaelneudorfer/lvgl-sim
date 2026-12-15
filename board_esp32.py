# ESP32 side of board.py: just uses lcd7.py (the tested Waveshare 7" setup
# with the anti-drift settings). Upload lcd7.py to the ESP32 next to this file.
# Sharing lcd7 means boot.py's lcd7.setup() and board.setup() return the
# same screen instead of initialising it twice.
import lcd7


def setup():
    return lcd7.setup()
