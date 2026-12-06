# Experiment 009 — Board A flash backup

## Goal

Preserve Board A's original firmware and startup animation before any firmware replacement.

## Reproduce

Connect only Board A. Use the confirmed serial port and an existing private directory outside the repository for the backups. First compare the startup script with the copy saved in [experiment 008](008-board-a-startup-script.md). Use a different filename for the new copy.

```sh
uv run --locked mpremote connect /dev/ttyUSB0 fs cp :main.py /path/to/private/backup/main-check.py
cmp /path/to/private/backup/main.py /path/to/private/backup/main-check.py
uv run --locked esptool --chip esp32 --port /dev/ttyUSB0 flash-id
uv run --locked esptool --chip esp32 --port /dev/ttyUSB0 --baud 460800 read-flash 0 ALL /path/to/private/backup/original-flash.bin
```

The serial loader reads the full flash starting at offset zero. Check the file size against the detected capacity, then save and verify its checksum from the backup directory.

```sh
stat -c '%s bytes' original-flash.bin
sha256sum original-flash.bin > original-flash.bin.sha256
sha256sum -c original-flash.bin.sha256
```

After the automatic reset, repeat the startup script copy and comparison. Keep the binaries, checksums, and raw device logs outside Git.

## Result

esptool 5.7.0 identified an ESP32-D0WDQ6-V3 (chip revision v3.0) and read all 4,194,304 bytes of its 4 MiB flash. The private backup file matched the detected size and its SHA-256 checksum passed verification. After the automatic reset, the first attempt to enter the raw REPL failed. A fresh serial connection succeeded, and the copied `main.py` still matched the preserved Matrix script byte for byte. The flash was not erased or written.
