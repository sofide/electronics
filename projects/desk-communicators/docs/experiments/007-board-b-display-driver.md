# Experiment 007 — Display driver on official MicroPython

## Goal

Draw text on Board B with the same official MicroPython firmware that provides ESP-NOW.

## Reproduce

Connect only Board B. From the Desk Communicators directory, retrieve the tested revision of [st7789py_mpy](https://github.com/russhughes/st7789py_mpy). Mount a temporary directory containing only the driver, the original TTGO T-Display configuration, and the bitmap font. Substitute the confirmed serial port if needed.

```sh
driver_dir="$(mktemp -d)"
git clone https://github.com/russhughes/st7789py_mpy.git "$driver_dir/upstream"
git -C "$driver_dir/upstream" checkout --detach 7265925bd0c092e8105200d18b2dba9dfbc12c27
mkdir "$driver_dir/mount"
cp "$driver_dir/upstream/lib/st7789py.py" \
   "$driver_dir/upstream/romfonts/vga1_8x16.py" \
   "$driver_dir/upstream/tft_configs/ttgo_tdisplay/tft_config.py" \
   "$driver_dir/mount/"
uv run --locked mpremote connect /dev/ttyUSB0 mount "$driver_dir/mount" \
   run docs/experiments/scripts/display_generic_firmware.py
```

[The script](scripts/display_generic_firmware.py) imports ESP-NOW and the display dependencies, initializes the display in portrait mode, and draws white text on a blue background. The display uses the onboard pins in the upstream configuration. The mounted files are read over USB and are not saved to the board filesystem.

## Result

The script completed on Board B running MicroPython 1.29.0. It reported that the draw completed and the ESP-NOW module was available in the same interpreter session. The user visually confirmed that the text appeared on the display.
