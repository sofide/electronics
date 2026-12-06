# Experiment 016 — Colored rows and white pulses

## Goal

Make incoming pulses easier to see and avoid redrawing the complete interface between them. Show the two most recent notices as colored rows with a relative age.

## Reproduce

Use the [setup from experiment 015](015-incoming-full-screen-alert.md#reproduce) in a terminal per board, adding `timed_rows=True`.

```sh
uv run --locked mpremote connect "$port" mount "$driver_dir/mount" \
  exec "peer_hex='$peer_hex'; peer_name='$peer_name'; top_gpio=35; flash_incoming=True; timed_rows=True" \
  run docs/experiments/scripts/direct_notices.py
```

Send one positive and one negative notice from different boards. Each receiver should alternate its full-screen color notice with a solid white screen twice, then restore the rows. The two rows keep their sender positions. The latest event on each board uses a brighter shade of its notice color. Ages begin at Ahora and advance to Hace 1 min and later hourly labels using the board's session clock. Notices and ages are cleared on restart. Leave a notice visible for at least a minute to check the age transition.

## Result

Both boards booted the variant and entered the Timbre screen. Host checks passed for the age thresholds and drawing bounds across both topics, empty and populated rows, and all four alerts. Physical confirmation of the pulses, colors, and elapsed-time display is pending.
