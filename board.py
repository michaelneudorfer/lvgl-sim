# Picks the right screen/touch setup for where the code is running.
#   import board
#   lv, display, touch = board.setup()
# Everything after that is identical on PC and on the ESP32.
import sys

WIDTH, HEIGHT = 800, 480   # ESP32-S3-Touch-LCD-7 panel size

_state = None


def setup():
    global _state
    if _state is None:
        if sys.platform == "linux":
            _state = _setup_sim()
        else:
            # On the ESP32: put your RGB panel + GT911 init in board_esp32.py
            # with a setup() that returns (lv, display, touch).
            import board_esp32
            _state = board_esp32.setup()
    return _state


def _setup_sim():
    import lcd_bus
    bus = lcd_bus.SDLBus(flags=0)
    fb = bus.allocate_framebuffer(WIDTH * HEIGHT * 2, 0)

    import lvgl as lv
    import sdl_display
    display = sdl_display.SDLDisplay(
        data_bus=bus,
        display_width=WIDTH,
        display_height=HEIGHT,
        frame_buffer1=fb,
        color_space=lv.COLOR_FORMAT.RGB565,   # same as the real panel
    )
    display.init()

    import sdl_pointer
    import task_handler
    touch = sdl_pointer.SDLPointer()          # mouse acts as the touchscreen
    global _th
    _th = task_handler.TaskHandler(duration=5)
    return lv, display, touch


def is_sim():
    return sys.platform == "linux"


def run():
    """Call at the end of an app. On the PC it keeps the simulator alive
    using SHORT sleeps -- a long time.sleep() blocks LVGL from drawing in the
    unix port. On the ESP32 it returns immediately (LVGL runs on a timer)."""
    if is_sim():
        import time
        while True:
            time.sleep_ms(5)
