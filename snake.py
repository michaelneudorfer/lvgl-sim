import board
lv, display, touch = board.setup()

scr = lv.screen_active()
scr.set_style_bg_color(lv.color_hex(0xFF0000), 0)

cube = lv.obj(scr)
cube.set_size(40, 40)
cube.set_style_bg_color(lv.color_hex(0x0000FF), 0)
cube.set_style_radius(0, 0)  # Makes corners sharp (0 = square, higher = rounded)
cube.set_style_border_width(0, 0)  # Removes default border
cube.set_pos(100, 100)
def move_loop(Lvgl_needs_a_thing_here):
    cube.set_x(cube.get_x() + 2)
    
# Runs move_loop every 30 milliseconds
lv.timer_create(move_loop, 30, None)

board.run()