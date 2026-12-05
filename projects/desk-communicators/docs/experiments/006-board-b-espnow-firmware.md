# Experiment 006 — Board B firmware with ESP-NOW

## Goal

Install official MicroPython on the backed-up Board B and verify that its serial console and ESP-NOW module are available.

## Reproduce

Download the standard `ESP32_GENERIC-20260824-v1.29.0.bin` image from the [official MicroPython ESP32 download page](https://micropython.org/download/ESP32_GENERIC/). The tested binary was 1,790,544 bytes with SHA-256 `e67ad6015a0a504c1fec9aa9bbf589d0432ed28e62546f4f8dd8a147f8bd95f6`.

Run from Desk Communicators with only the intended board connected. Check the confirmed serial port and verify the full flash backup before erasing. The erase step removes the installed firmware and files. For Board B, compare the device identity with the private backup log before proceeding.

```sh
uv run --locked esptool --chip esp32 image-info /path/to/ESP32_GENERIC-20260824-v1.29.0.bin
uv run --locked esptool --chip esp32 --port /dev/ttyUSB0 flash-id
uv run --locked esptool --chip esp32 --port /dev/ttyUSB0 erase-flash
uv run --locked esptool --chip esp32 --port /dev/ttyUSB0 --baud 460800 write-flash 0x1000 /path/to/ESP32_GENERIC-20260824-v1.29.0.bin
uv run --locked mpremote connect /dev/ttyUSB0 run docs/experiments/scripts/inspect_runtime.py
```

## Result

The backup checksum and connected device identity matched. esptool verified the written data and reset Board B. The board responded over USB as MicroPython 1.29.0, build `ESP32_GENERIC`. The `espnow` import succeeded and the native `st7789` import failed. Display compatibility and wireless packet exchange remain separate experiments.
