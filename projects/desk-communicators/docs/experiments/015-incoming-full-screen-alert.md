# Experiment 015 — Full-screen incoming alert

## Goal

Make an incoming notice visible at a glance without requiring acknowledgment. A positive notice briefly fills the screen green and a negative or delayed notice fills it red. The color view shows the sender and message. It appears twice, alternating with the normal rows every 750 ms for a three-second sequence.

## Reproduce

Use the driver mount, port, peer address, and peer name from [experiment 014](014-notice-rows.md#reproduce). Both boards reported GPIO35 as the upper button in the landscape orientation used in that experiment. Set `top_gpio=35` to reuse that mapping or omit it to calibrate again.

```sh
uv run --locked mpremote connect "$port" mount "$driver_dir/mount" \
  exec "peer_hex='$peer_hex'; peer_name='$peer_name'; top_gpio=35; flash_incoming=True" \
  run docs/experiments/scripts/direct_notices.py
```

Send a positive and a negative notice, then switch roles. The receiver should show the colored notice twice and return to its two rows. The sender updates its own row without flashing. The timer runs inside the input loop, so the device can still handle buttons and radio packets. A new received notice replaces the current alert and restarts its timer.

## Result

Both boards entered the Timbre screen. Board B sent Yo atiendo and No puedo atender. Board A received both notices and logged the completion of each alert sequence. The user tried the alert on the physical boards and liked the result.
