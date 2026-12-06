# Experiment 012 — Synchronize two displays with the front buttons

## Goal

Start both displays at `Hola`. Press a front button on either board to toggle both displays between `Hola` and `Hasta luego`.

## Reproduce

Connect both boards with USB data cables. Use the driver, font, and configuration from [experiment 007](007-board-b-display-driver.md#reproduce) to prepare the host mount directory. Identify the two serial ports. To get each station MAC address, run this command for each port, substituting its device path.

```sh
uv run --locked mpremote connect /dev/ttyUSB0 exec \
  'import network; s=network.WLAN(network.WLAN.IF_STA); s.active(True); print(s.config("mac").hex()); s.active(False)'
```

In two terminals, run the following command once per board. Set `port` to the port of the local board and `peer_hex` to the 12 hexadecimal characters from the other board. Set `driver_dir` to the same directory used to prepare the host mount. Keep the actual addresses outside Git.

```sh
uv run --locked mpremote connect "$port" mount "$driver_dir/mount" \
  exec "peer_hex='$peer_hex'" run docs/experiments/scripts/sync_display.py
```

The [experiment script](scripts/sync_display.py) reads the two active-low front buttons and requires an input change to stay stable for 35 ms before accepting it. Both displays start in the same state. A press sends a toggle event over ESP-NOW on channel 6. The sender updates its display after a radio acknowledgment, and the receiver updates after reading the event. This experiment assumes both boards are running and receive each event. Restart both scripts together to reset the state. Press Ctrl+C in each terminal to stop the experiment.

## Result

Both boards started at `Hola`. The serial logs showed front-button events on both boards, each followed by a matching radio-driven display update on the other board. The user confirmed visually that the synchronization worked. The test ran from the host in memory using the mounted display driver. The demo is not installed for automatic startup.
