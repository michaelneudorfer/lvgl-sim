import board
lv, display, touch = board.setup()
speed = 1000
scr = lv.screen_active()
scr.set_style_bg_color(lv.color_hex(0xFF0000), 0)
scr.remove_flag(lv.obj.FLAG.SCROLLABLE)  # no scrollbar when the cube goes off-screen
w = scr.get_width()
h = scr.get_height()
cube = lv.obj(scr)
cube.set_size(50, 50)
cube.set_style_bg_color(lv.color_hex(0x0000FF), 0)
cube.set_style_radius(0, 0)  # Makes corners sharp (0 = square, higher = rounded)
cube.set_style_border_width(0, 0)  # Removes default border
cube.set_pos(0, 0)

direction = None
score = 0

def on_gesture(event):
    global score, direction
    # Get the active touch input device (use lv.indev_active() if on LVGL v9)
    indev = lv.indev_active()
    direction = indev.get_gesture_dir()
    
    if direction == lv.DIR.RIGHT:
        cube.set_pos(cube.get_x() + 67, cube.get_y())
    
    if direction == lv.DIR.LEFT:
        cube.set_pos(cube.get_x() - 67, cube.get_y())
    
    if direction == lv.DIR.TOP:
        cube.set_pos(cube.get_x(), cube.get_y() + 67)

    if direction == lv.DIR.BOTTOM:
        cube.set_pos(cube.get_x(), cube.get_y() - 67)


def Move(timer):
    if direction == lv.DIR.RIGHT:
        cube.set_pos(cube.get_x() + 67, cube.get_y())
    
    elif direction == lv.DIR.LEFT:
        cube.set_pos(cube.get_x() - 67, cube.get_y())
    
    elif direction == lv.DIR.TOP:
        cube.set_pos(cube.get_x(), cube.get_y() + 67)

    elif direction == lv.DIR.BOTTOM:
        cube.set_pos(cube.get_x(), cube.get_y() - 67)
    if cube.get_x() > w:
        cube.set_pos(cube.get_x() % w - 10, cube.get_y())
    if cube.get_y() > h:
        cube.set_pos(cube.get_x(), cube.get_y() - h)
    print(cube.get_x())
    
scr.add_event_cb(on_gesture, lv.EVENT.GESTURE, None)
lv.timer_create(Move, speed, None)

board.run()
