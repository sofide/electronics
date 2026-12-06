# Experiment 014 — Separate sender rows and button icons

## Goal

Keep the latest incoming and outgoing notices visible at the same time. Use a narrow action strip on the right that matches the physical upper and lower buttons in landscape orientation.

## Reproduce

Use the driver mount and station address setup from [experiment 012](012-synced-displays.md#reproduce). In each terminal, set `port` to the local serial port and `peer_hex` to the other board's address. Set `peer_name` to the name that should appear on the remote row of the local display (up to eight characters for this prototype). The script runs in memory.

```sh
uv run --locked mpremote connect "$port" mount "$driver_dir/mount" \
  exec "peer_hex='$peer_hex'; peer_name='$peer_name'" run docs/experiments/scripts/direct_notices.py
```

When each display asks, tap its physical upper button. The script uses that input to map the upper and lower controls for the session. The upper check mark sends the affirmative notice and the lower minus sends the negative or delayed notice. Holding the upper button changes the send topic without altering the displayed notices. An incoming notice updates only the named row. A successful radio acknowledgment updates the `Yo` row. An unacknowledged send leaves the last successful notice visible and displays a status beside `Yo`.

## Result

Both boards reached the upper-button calibration prompt. A host check verified the drawing bounds for all combinations of two topics and the empty or populated notice rows. The user liked the rows layout. Both boards reported GPIO35 as the upper button. The serial logs confirmed delivery from Board A to Board B of Yo atiendo, Ya puedo comer, and Me demoro.
