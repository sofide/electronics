# Experiment 017 — Readable pulses and quiet age updates

## Goal

Keep the notice legible throughout the alert, and update its age without flashing the surrounding interface.

## Reproduce

Use the [setup from experiment 016](016-colored-rows-and-white-pulses.md#reproduce) in one terminal per board, with `readable_pulses=True`.

```sh
uv run --locked mpremote connect "$port" mount "$driver_dir/mount" \
  exec "peer_hex='$peer_hex'; peer_name='$peer_name'; top_gpio=35; flash_incoming=True; timed_rows=True; readable_pulses=True" \
  run docs/experiments/scripts/direct_notices.py
```

Send a notice. The receiving display alternates between white text over its notice color and notice-colored text over white. The name and message stay at the same coordinates. The alert runs for four color/white cycles, with 500 ms per phase, then restores the notice rows.

Leave a row alone for one minute. The age should change from Ahora to Hace 1 min. Only the 96 × 16 pixel age field is repainted for an age-only update. A new notice or topic change still updates the layout.

## Validation

Host checks verified the text positions and inverted colors for all four notice types and the bounds of both age fields.

Both boards booted the variant. Board B sent Yo atiendo, and Board A received it and reported Alert complete. The user confirmed on the physical display that the minute transition worked and was much subtler than the previous full-screen redraw. Visual feedback on the revised pulse sequence is pending.

## Action strip color

The action strip uses a dark blue-gray background (RGB 38, 53, 62) with the existing green check and red minus. Both boards initialized the demo with this palette. The user liked the softer palette on the physical boards.
