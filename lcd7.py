# Board setup for Waveshare ESP32-S3-Touch-LCD-7 (800x480) on lvgl_micropython.
#
# ALWAYS start the screen through this file, in every script:
#
#     import lcd7
#     lv, display, touch = lcd7.setup()
#
# It holds the settings that stop the picture drifting sideways, so no script
# has to copy them (and none can get them wrong).
# Calling setup() more than once is safe: it returns the same objects.

from machine import Pin, SoftI2C
import time

WIDTH, HEIGHT = 800, 480

# --- Anti-drift settings: don't change these unless you test for drift ---
# Pixel clock. Lower = less PSRAM bandwidth = stable image. 12 MHz is ~29 fps.
PCLK_HZ = 12_000_000
# LVGL draw-buffer height in lines. The buffers live in fast internal RAM, not
# PSRAM. The RGB driver keeps its own full-screen framebuffers in PSRAM.
DRAW_BUF_LINES = 40

_state = None
_keep = None   # references that must not be garbage-collected


def _wake_board():
    # Touch reset and backlight are on the CH422G I/O expander, not on GPIOs.
    exio = SoftI2C(scl=Pin(9), sda=Pin(8), freq=100000)
    exio.writeto(0x24, b'\x01')      # CH422G: outputs enabled
    exio.writeto(0x38, b'\x2C')      # touch reset LOW, backlight ON
    time.sleep_ms(100)
    Pin(4, Pin.OUT, value=0)         # INT low during reset -> GT911 uses 0x5D
    time.sleep_ms(100)
    exio.writeto(0x38, b'\x2E')      # release touch reset
    time.sleep_ms(200)
    Pin(4, Pin.IN)


def setup():
    """Start display + touch + LVGL refresh. Returns (lv, display, touch)."""
    global _state, _keep
    if _state is not None:
        return _state

    _wake_board()

    import lcd_bus
    import rgb_display
    import lvgl as lv

    bus = lcd_bus.RGBBus(
        hsync=46, vsync=3, de=5, pclk=7,
        # data0-4 = Blue, data5-10 = Green, data11-15 = Red
        data0=14, data1=38, data2=18, data3=17, data4=10,
        data5=39, data6=0, data7=45, data8=48, data9=47, data10=21,
        data11=1, data12=2, data13=42, data14=41, data15=40,
        freq=PCLK_HZ,
        hsync_front_porch=8, hsync_back_porch=8, hsync_pulse_width=4,
        vsync_front_porch=8, vsync_back_porch=8, vsync_pulse_width=4,
        pclk_active_low=True,
    )

    buf_size = WIDTH * DRAW_BUF_LINES * 2    # RGB565 = 2 bytes per pixel
    mem = lcd_bus.MEMORY_INTERNAL | lcd_bus.MEMORY_DMA
    fb1 = bus.allocate_framebuffer(buf_size, mem)
    fb2 = bus.allocate_framebuffer(buf_size, mem)

    lv.init()

    display = rgb_display.RGBDisplay(
        data_bus=bus,
        display_width=WIDTH,
        display_height=HEIGHT,
        frame_buffer1=fb1,
        frame_buffer2=fb2,
        color_space=lv.COLOR_FORMAT.RGB565,
    )
    display.init()

    import i2c
    import gt911

    i2c_bus = i2c.I2C.Bus(host=0, scl=9, sda=8, freq=400000, use_locks=False)
    touch_dev = i2c.I2C.Device(
        bus=i2c_bus, dev_id=gt911.I2C_ADDR, reg_bits=gt911.BITS
    )
    touch = gt911.GT911(touch_dev)

    import task_handler
    th = task_handler.TaskHandler()

    # keep references so nothing gets garbage-collected
    _state = (lv, display, touch)
    _keep = (bus, fb1, fb2, i2c_bus, touch_dev, th)
    return _state
