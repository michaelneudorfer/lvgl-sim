# LVGL Simulator (MicroPython) for the Waveshare ESP32-S3-Touch-LCD-7

Write LVGL apps in MicroPython on your PC, see them in a window, then copy the
**same files** to the ESP32 unchanged. The simulator is the unix/SDL build of
[lvgl_micropython](https://github.com/lvgl-micropython/lvgl_micropython)
(LVGL 9.4, MicroPython 1.27). The window is 800×480 RGB565, the same as the
real panel. The mouse stands in for the touchscreen.

Works on Linux and on Windows through **WSL2** (the window shows up through WSLg).

---

## 1. Install (one time)

On Windows, open an **Ubuntu (WSL)** terminal first. Then:

```bash
git clone https://github.com/michaelneudorfer/lvgl-sim.git
cd lvgl-sim
./setup.sh
```

`setup.sh` installs the build packages (it asks for your sudo password), clones
`lvgl_micropython` at a tested commit into `./lvgl_micropython/`, and builds
the simulator. Expect 10–20 minutes and about 1 GB of disk.

The binary ends up at `lvgl_micropython/build/lvgl_micropy_unix`. To use one
built somewhere else, set `LVGL_SIM_BIN=/path/to/lvgl_micropy_unix`.

## 2. Run an app

```bash
./run.sh              # runs main.py
./run.sh hello.py     # runs any other app
```

Close the window or press **Ctrl+C** to stop. If it hangs, run
`pkill -9 lvgl_micropy` (it ignores normal kill signals).

### From Windows without a terminal
Drag a `.py` file onto **`sim.bat`**, or double-click it to run `main.py`.
First open `sim.bat` in Notepad and set `DISTRO` (your WSL distro name, see
`wsl -l`) and `DIR` (the folder in WSL where you cloned this repo).

### From Thonny
Thonny → *Tools → Options → Interpreter* → **MicroPython (SSH)**, and point it
at `thonny-sim.sh` in this folder. You then get the simulator REPL, with the
WSLg display already set up.

## 3. Writing an app

Every app starts and ends the same way:

```python
import board
lv, display, touch = board.setup()

scr = lv.screen_active()
lbl = lv.label(scr)
lbl.set_text("Hello")
lbl.center()

board.run()        # keeps the sim alive; returns at once on the ESP32
```

`board.py` checks where it's running:
- **PC:** SDL window plus mouse input.
- **ESP32:** `board_esp32.py` → `lcd7.py` (RGB panel + GT911 touch).

Everything between `setup()` and `run()` is the same on both.

**Important:** don't use a long `time.sleep(1)` in the simulator. It stops LVGL
from drawing and the window goes blank. Use `lv.timer_create(...)` for
repeating work (see `snake.py`). If you must loop, use `time.sleep_ms(5)`.

## 4. Putting it on the ESP32

Copy these to the board (Thonny or `mpremote cp`):

```
board.py  board_esp32.py  lcd7.py  <your_app>.py
```

Name your app `main.py` if you want it to start on boot.

## Files

| File | What it is |
|---|---|
| `setup.sh` | Installs deps and builds the simulator |
| `run.sh` | Runs an app in the simulator |
| `sim.bat` | Windows drag-and-drop launcher (via WSL) |
| `thonny-sim.sh` | Interpreter script for Thonny SSH mode |
| `board.py` | Picks sim or real hardware |
| `board_esp32.py`, `lcd7.py` | Waveshare 7" display + touch setup |
| `hello.py`, `main.py`, `test.py`, `snake.py`, `brbr.py`, `Grid.py` | Example apps |
