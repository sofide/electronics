# Experiment 010 — Board A firmware with ESP-NOW

## Procedure

With only Board A connected, verify the [original flash backup](009-board-a-flash-backup.md) against its saved SHA-256 checksum. Compare the connected device identity with the private Board A backup log before erasing it.

Repeat the [firmware installation and serial check from experiment 006](006-board-b-espnow-firmware.md#reproduce) using the same standard MicroPython 1.29.0 image and the confirmed Board A port. The erase removes the original startup script from the board. The private backup contains the original flash and a separately readable copy of the script.

## Result

The backup checksum, firmware image checksum, and Board A identity matched before erase. esptool wrote and verified all 1,790,544 image bytes at offset `0x1000`. After reset, the serial check reported MicroPython 1.29.0, build `ESP32_GENERIC`. The `espnow` import succeeded. The native `st7789` import failed, as it did on Board B with this image.

Both boards now have the same ESP-NOW-capable firmware. Packet exchange has yet to be tested.
