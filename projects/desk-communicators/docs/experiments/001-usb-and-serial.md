# Experiment 001 — USB and the MicroPython console

## Goal

Use Board A to distinguish USB detection, serial communication, and code execution on the board. Board A is the unit previously used in the MicroPython experiments. Board B remains in its package.

## Phase 1 — Identify and observe USB

1. With both boards disconnected, photograph both sides of Board A or transcribe its visible markings. Compare with the vendor references in [Hardware](../hardware.md).
2. Capture a baseline USB listing and keep Board B disconnected. Plug Board A directly into the computer using a USB data cable. Use only the board's USB connector for power and data.
3. Compare USB IDs and serial devices before and after. Unplug Board A to verify that the new entries disappear. If the board powers up but no new USB device appears, try a known data cable and another host port.
4. Record the markings, evidence for the model and revision, vendor and product IDs, and any serial device. Review the evidence before selecting a firmware target.

On the host, use `lsusb` and inspect `/dev/serial/by-id`, `/dev/ttyUSB*`, and `/dev/ttyACM*`. If USB device nodes are unavailable to the development session, compare vendor and product IDs under `/sys/bus/usb/devices` and check `/sys/class/tty` for USB or ACM entries.

## Phase 2 — Inspect the installed runtime and run a script

After reviewing Phase 1, use the confirmed serial port to check for a MicroPython REPL, the interactive console on the board. From the Desk Communicators project directory, run `uv run --locked mpremote connect <port> repl` on the development computer, substituting the confirmed device path for `<port>`. Record the runtime version and check whether `st7789` and `espnow` can be imported. Run a short counter from the host and check its output. If the installed firmware needs to change, review image compatibility and file preservation with the user before writing flash.

## Observations

The initial development session could read USB metadata under sysfs and showed no USB or ACM serial device. Direct enumeration with `lsusb` failed in that session. Board connection and firmware behavior remain to be tested.

The second USB baseline, before requesting the connection of Board A, exposed no `/dev/ttyUSB*` or `/dev/ttyACM*` nodes. No firmware or files have been written to the board.
