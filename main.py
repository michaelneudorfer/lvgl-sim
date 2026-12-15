import board
lv, display, touch = board.setup()

scr = lv.screen_active()
scr.set_style_bg_color(lv.color_hex(0x1E2630), 0)

title = lv.label(scr)
title.set_text("LVGL simulator - 800x480")
title.set_style_text_color(lv.color_hex(0xFFFFFF), 0)
title.align(lv.ALIGN.TOP_MID, 0, 30)

count = 0
btn = lv.button(scr)
btn.set_size(240, 80)
btn.align(lv.ALIGN.CENTER, 0, -40)
btn_label = lv.label(btn)
btn_label.set_text("Tap me")
btn_label.center()

def on_click(e):
    global count
    count += 1
    btn_label.set_text("Tapped %d times" % count)

btn.add_event_cb(on_click, lv.EVENT.CLICKED, None)

slider = lv.slider(scr)
slider.set_width(400)
slider.align(lv.ALIGN.CENTER, 0, 70)
val = lv.label(scr)
val.set_text("0")
val.set_style_text_color(lv.color_hex(0xFFFFFF), 0)
val.align_to(slider, lv.ALIGN.OUT_BOTTOM_MID, 0, 15)
slider.add_event_cb(lambda e: val.set_text(str(slider.get_value())),
                    lv.EVENT.VALUE_CHANGED, None)

board.run()
