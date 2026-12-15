import board
lv, display, touch = board.setup()
# 1. Create a single 25x25px RGB565 tile (fits 800x480 cleanly: 32x19.2 -> use 20 or 40 for exact fit)
TILE_SIZE = 40  # 40px divides both 800 (20 cols) and 480 (12 rows) with zero remainder
BG_COLOR = 0xFFFF      # White (RGB565: 0xFFFF)
LINE_COLOR = 0xCE79    # Light gray ~#CCCCCC (RGB565: 0xCE79)

# Build raw little-endian RGB565 pixel buffer in memory (40 * 40 * 2 = 3,200 bytes)
tile_buf = bytearray(TILE_SIZE * TILE_SIZE * 2)

for y in range(TILE_SIZE):
    for x in range(TILE_SIZE):
        # Draw 1px gray border along the top (y == 0) and left (x == 0) edges
        color = LINE_COLOR if (x == 0 or y == 0) else BG_COLOR
        idx = (y * TILE_SIZE + x) * 2
        tile_buf[idx] = color & 0xFF
        tile_buf[idx + 1] = (color >> 8) & 0xFF

# Keep tile_buf and tile_dsc in global scope so MicroPython doesn't garbage-collect them
tile_dsc = lv.image_dsc_t({
    "header": {
        "cf": lv.COLOR_FORMAT.RGB565,
        "w": TILE_SIZE,
        "h": TILE_SIZE,
    },
    "data_size": len(tile_buf),
    "data": tile_buf,
})

# 2. Apply the tile as a repeating background on the active screen
scr = lv.screen_active()
scr.set_style_bg_image_src(tile_dsc, 0)
scr.set_style_bg_image_tiled(True, 0)
scr.set_style_bg_image_opa(lv.OPA.COVER, 0)
board.run()