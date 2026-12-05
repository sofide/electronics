# Experiment 005 — Board B flash backup

## Goal

Identify Board B's flash capacity and preserve its existing image before testing a different firmware.

## Reproduce

Connect only Board B. From the project directory, substitute the confirmed port and a private directory outside this repository. The commands temporarily boot the ESP32 into its serial loader and read flash.

```sh
uv run --locked esptool --chip esp32 --port /dev/ttyUSB0 flash-id
uv run --locked esptool --chip esp32 --port /dev/ttyUSB0 --baud 460800 read-flash 0 ALL /path/to/private/backup/original-flash.bin
sha256sum /path/to/private/backup/original-flash.bin
```

Keep the binary, checksum, and raw tool logs with the private backup. The raw logs may include the board's MAC address.

## Result

esptool 5.7.0 identified an ESP32-D0WDQ6-V3 (chip revision v3.0) and 4 MiB of flash. It read all 4,194,304 bytes from offset zero. The private backup file size matched the detected capacity and its SHA-256 checksum passed verification. After the automatic reset, the board responded over serial with MicroPython 1.17.0. The backup is stored outside Git. The flash was not erased or written.
