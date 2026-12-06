# Experiment 011 — First ESP-NOW packet

## Goal

Send `Hola` from Board A to Board B over ESP-NOW and verify the payload on Board B's serial console.

## Reproduce

Connect both boards to the same computer with USB data cables. Confirm which serial port belongs to each board before running the commands from the project directory. The test used `/dev/ttyUSB0` for Board A and `/dev/ttyUSB1` for Board B.

In the receiver terminal, run the [receive script](scripts/espnow_receive.py). It enables the Wi-Fi station interface on channel 6 and prints its MAC address after `Ready:`. It then waits up to 20 seconds.

```sh
uv run --locked mpremote connect /dev/ttyUSB1 run docs/experiments/scripts/espnow_receive.py
```

In a second terminal, set `peer_hex` to the receiver address printed after `Ready:` and run the [send script](scripts/espnow_send.py). Use the 12 hexadecimal characters without separators. Both boards use channel 6 and neither needs an access point. Keep the actual address out of Git.

```sh
uv run --locked mpremote connect /dev/ttyUSB0 \
  exec "peer_hex='$peer_hex'" run docs/experiments/scripts/espnow_send.py
```

## Result

The sender reported `Radio acknowledged: True`. The receiver independently printed `Received: Hola`, confirming that the application received the expected bytes. The USB ports carried the commands and serial output. The payload traveled directly between the radios. Both scripts ran in memory and turned off their radio interfaces at the end.

The next check is to exchange sender and receiver roles.
