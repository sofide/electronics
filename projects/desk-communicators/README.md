# Desk Communicators

A learning project to build two wireless desktop devices for sending preset messages and replies between rooms. Each device will be able to send and receive. The initial prototypes will use USB power and the boards' built-in controls.

Board A is an original TTGO T-Display with a V1.1 PCB marking. USB, serial execution, and the built-in display and buttons are verified. Board B has the same model and PCB revision markings and is visible over USB. Board A retains its original MicroPython 1.17.0 and display driver. Board B has a verified backup of its original 4 MiB flash and now runs official MicroPython 1.29.0 with ESP-NOW. Board B also displays text with the `st7789py` driver mounted over USB. Board A booted the Matrix example, and its startup script was preserved outside Git. Board A has a verified full flash backup. The next step is to install the ESP-NOW-capable firmware on Board A.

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

## Host tools

Use uv to install the locked host dependencies and run mpremote from this directory.

```sh
uv sync --locked
uv run --locked mpremote --version
```

Each experiment links to its scripts and run commands. The `mpremote run` command reads a local script and executes it in the board interpreter without saving the script to the board filesystem. Connect only the target board and close any other serial console before running an experiment.
