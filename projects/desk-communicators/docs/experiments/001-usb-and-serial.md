# Experiment 001 — USB and serial firmware

## Goal

Use Board A to distinguish USB detection, firmware build, upload, and runtime output.

## Phase 1 — Identify and observe USB

1. With both boards disconnected, photograph both sides of Board A or transcribe its visible markings. Compare with the vendor references in [Hardware](../hardware.md).
2. Capture a baseline USB listing and keep Board B disconnected. Plug Board A directly into the computer using a USB data cable. Use only the board's USB connector for power and data.
3. Compare USB IDs and serial devices before and after. Unplug Board A to verify that the new entries disappear. If the board powers up but no new USB device appears, try a known data cable and another host port.
4. Record the markings, evidence for the model and revision, vendor and product IDs, and any serial device. Review the evidence before selecting a firmware target.

On the host, use `lsusb` and inspect `/dev/serial/by-id`, `/dev/ttyUSB*`, and `/dev/ttyACM*`. If USB device nodes are unavailable to the development session, compare vendor and product IDs under `/sys/bus/usb/devices` and check `/sys/class/tty` for USB or ACM entries.

## Phase 2 — Build, upload, and observe

After reviewing Phase 1, choose the board target and toolchain with the user. Build a minimal program that emits a counter periodically over serial. Explain how uploading writes flash and agree on the board and port before uploading. Observe several increments, reset the board, and check whether the counter starts over.

## Observations

The initial development session could read USB metadata under sysfs and showed no USB or ACM serial device. Direct enumeration with `lsusb` failed in that session. Board connection and firmware behavior remain to be tested.
