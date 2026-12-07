# Desk Communicators

A learning project to build two wireless desktop devices for sending preset messages and replies between rooms. Each device will be able to send and receive. The initial prototypes will use USB power and the boards' built-in controls.

Both original TTGO T-Display boards have the V1.1 PCB marking and now run official MicroPython 1.29.0 with ESP-NOW. Their original 4 MiB flash images are backed up. Board B displays text with the `st7789py` driver mounted over USB. Both boards exchange ESP-NOW messages and can toggle their displays together from a front button on either unit. The direct-notice prototype offers Timbre and Almuerzo with two preset notices each. Both boards run it automatically on power-up from their local filesystems.

- [Hardware inventory and identification](docs/hardware.md)
- [Learning notes](docs/learning.md)
- [Design decisions](docs/decisions.md)
- [Roadmap](docs/roadmap.md)
- [Experiment 001: USB and the MicroPython console](docs/experiments/001-usb-and-serial.md)
- [Experiment 002: LCD image and backlight](docs/experiments/002-display-backlight.md)
- [Experiment 003: Built-in buttons](docs/experiments/003-built-in-buttons.md)
- [Experiment 004: Board B bring-up](docs/experiments/004-board-b-bring-up.md)
- [Experiment 005: Board B flash backup](docs/experiments/005-board-b-flash-backup.md)
- [Experiment 006: Board B firmware with ESP-NOW](docs/experiments/006-board-b-espnow-firmware.md)
- [Experiment 007: Display driver on official MicroPython](docs/experiments/007-board-b-display-driver.md)
- [Experiment 008: Board A startup script](docs/experiments/008-board-a-startup-script.md)
- [Experiment 009: Board A flash backup](docs/experiments/009-board-a-flash-backup.md)
- [Experiment 010: Board A firmware with ESP-NOW](docs/experiments/010-board-a-espnow-firmware.md)
- [Experiment 011: First ESP-NOW packet](docs/experiments/011-first-espnow-packet.md)
- [Experiment 012: Synchronize two displays with the front buttons](docs/experiments/012-synced-displays.md)
- [Experiment 013: Direct notices](docs/experiments/013-direct-notices.md)
- [Experiment 014: Separate sender rows and button icons](docs/experiments/014-notice-rows.md)
- [Experiment 015: Full-screen incoming alert](docs/experiments/015-incoming-full-screen-alert.md)
- [Experiment 016: Colored rows and white pulses](docs/experiments/016-colored-rows-and-white-pulses.md)
- [Experiment 017: Readable pulses and quiet age updates](docs/experiments/017-readable-pulses-and-quiet-ages.md)
- [Experiment 018: Autonomous startup](docs/experiments/018-autonomous-startup.md)
- [Experiment 019: Failed delivery feedback](docs/experiments/019-failed-delivery-feedback.md)
- [Experiment 020: Peer presence](docs/experiments/020-peer-presence.md)

## Host tools

Use uv to install the locked host dependencies and run mpremote from this directory.

```sh
uv sync --locked
uv run --locked mpremote --version
```

Each experiment links to its scripts and run commands. The `mpremote run` command reads a local script and executes it in the board interpreter without saving the script to the board filesystem. Connect only the target board and close any other serial console before running an experiment.
