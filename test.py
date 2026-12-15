# Screen/touch setup lives in board.py (sim on PC, lcd7 on ESP32)
import board
lv, display, touch = board.setup()

# ------------------------------------------------------------------
# The user interface
# ------------------------------------------------------------------
def btngetpos(button):
    return button.get_x(), button.get_y()

scr = lv.screen_active()
scr.set_style_bg_color(lv.color_hex(0xBF3330), 0)

# Title
title = lv.label(scr)
title.set_text("I'm on th6767e screen!")
title.set_style_text_color(lv.color_hex(0xFFFFF0), 0)
title.align(lv.ALIGN.TOP_MID, 0, 30)

# Button with a click counter
count = 0

btn = lv.button(scr)
btn.set_size(230, 80)
btn.align(lv.ALIGN.CENTER, 0, -40)

btn_label = lv.label(btn)
btn_label.set_text("I'm on the button!")
btn_label.center()

def on_button(event):
    global count
    count += 3
    btn_label.set_text("Tapped " + str(count) + " times")

btn.add_event(on_button, lv.EVENT.CLICKED, None)

# Slider with a value label
slider = lv.slider(scr)
slider.set_width(380)
slider.set_range(0, 100)
slider.align_to(scr, lv.ALIGN.CENTER, 0, 80)

slider_label = lv.label(scr)
slider_label.set_text(lv.SYMBOL.DOWN + " Move Down")
slider_label.set_style_text_color(lv.color_hex(0xFFF321), 0)
slider_label.align_to(slider, lv.ALIGN.OUT_BOTTOM_MID, 0, 20)

def on_slider(event):
    meow = slider.get_value() * 3
    slider_label.set_text(f"Slider: {meow}")

slider.add_event_cb(on_slider, lv.EVENT.VALUE_CHANGED, None)
board.run()
