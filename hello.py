import board
lv, display, touch = board.setup()

scr = lv.screen_active()
scr.set_style_bg_color(lv.color_hex(0x1E2630), 0)

btn = lv.button(scr)
btn.set_size(300, 100)
btn.center()

label = lv.label(btn)
label.set_text("Hello from LVGL!")
label.center()

def on_click(e):
    label.set_text("Clicked!")
    print("button clicked")

btn.add_event_cb(on_click, lv.EVENT.CLICKED, None)

board.run()
