@echo off
rem Drag a .py file onto this (or double-click to run main.py) to open it in the LVGL simulator.
rem Set DISTRO / DIR to your WSL distro and the folder (inside WSL) where this repo lives.
set DISTRO=Ubuntu-22.04
set DIR=~/lvgl-sim/app
wsl -d %DISTRO% -- bash -lc "cd %DIR% && ./run.sh '%~nx1'"
pause
