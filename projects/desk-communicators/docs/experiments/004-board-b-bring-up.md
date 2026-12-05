# Experiment 004 — Board B bring-up

With Board A disconnected, connect Board B using USB. Check the reported USB adapter and open the existing interpreter using the project-locked mpremote. Query the runtime version and attempt both module imports from RAM.

## Reproduce

Run from the Desk Communicators project directory. Replace `/dev/ttyUSB0` if your board has a different port.

Inspect the runtime and check both module imports using [`inspect_runtime.py`](scripts/inspect_runtime.py).

```sh
uv run --locked mpremote connect /dev/ttyUSB0 run docs/experiments/scripts/inspect_runtime.py
```

## Result

Board B enumerated as a CP2104 bridge (`10c4:ea60`) on `/dev/ttyUSB0`. The installed runtime identified itself as `TTGO T-Display with ESP32` and reported MicroPython 1.17.0, build `v1.17-231-g0892ebe09-dirty on 2021-12-12`. Importing `st7789` succeeded. Importing `espnow` raised ImportError, as on Board A. No files or firmware were uploaded.

Next, evaluate firmware options that support ESP-NOW and identify how to retain display support before changing either board.
