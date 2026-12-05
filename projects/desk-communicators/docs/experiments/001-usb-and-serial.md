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

## Reproduce

Run from the Desk Communicators project directory. Replace `/dev/ttyUSB0` if your board has a different port.

Inspect the runtime and check both module imports using [`inspect_runtime.py`](scripts/inspect_runtime.py).

```sh
uv run --locked mpremote connect /dev/ttyUSB0 run docs/experiments/scripts/inspect_runtime.py
```

Run the counter and expect 1, 2, and 3 in the terminal using [`serial_counter.py`](scripts/serial_counter.py).

```sh
uv run --locked mpremote connect /dev/ttyUSB0 run docs/experiments/scripts/serial_counter.py
```

## Observations

The initial development session could read USB metadata under sysfs and showed no USB or ACM serial device. Direct enumeration with `lsusb` failed in that session. Board connection and firmware behavior remain to be tested.

The second USB baseline, before requesting the connection of Board A, exposed no `/dev/ttyUSB*` or `/dev/ttyACM*` nodes. No firmware or files have been written to the board.

After Board A was connected, Linux enumerated a CP2104 USB-to-UART bridge at USB ID `10c4:ea60` and bound it to the `cp210x` driver. The host exposed `/dev/ttyUSB0` with group `dialout`. These observations identify the bridge and serial port. After unplugging Board A, the user confirmed that both the USB entry and the serial device disappeared. A follow-up sysfs check also found neither the bridge nor the serial device. On reconnection, Linux again reported ttyUSB0 in sysfs. The user supplied the PCB markings, and the identification and pin references are recorded in [Hardware](../hardware.md). REPL access remains to be checked.

The first runtime query with mpremote could not open `/dev/ttyUSB0`. A direct open returned `Permission denied`. On the host, the device node was owned by `root:dialout` with mode `0660`, and the current account groups did not include `dialout`. The query did not reach the board.

The user added the account to `dialout`. The system group database reflects the change, but the existing agent process still lacks that group. A process with the updated group credentials is needed to query the board.

After the session picked up `dialout`, mpremote 1.29.0 connected to `/dev/ttyUSB0`. The runtime reported MicroPython 1.17.0, build `v1.17-231-g0892ebe09-dirty on 2021-12-12`, and machine `TTGO T-Display with ESP32`. Importing `st7789` succeeded. Importing `espnow` raised ImportError. A second command ran a RAM-only counter with 250 ms between values and returned `1`, `2`, and `3`. No files or firmware were uploaded.
