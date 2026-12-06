# Experiment 013 — Direct notices

## Goal

Try a two-button interface for sending a status notice about the sender. The receiver can read it without taking an action.

| Topic | Left tap | Right tap |
| --- | --- | --- |
| Timbre | Yo atiendo | No puedo atender |
| Almuerzo | Ya puedo comer | Me demoro |

Hold the left button for about 650 ms to change the local topic. A short tap sends on release. The two buttons are active-low and use GPIO0 (left) and GPIO35 (right) in landscape orientation, as documented in the upstream T-Display configuration. The script filters button bounce before acting.

## Reproduce

Use the driver mount and station address setup from [experiment 012](012-synced-displays.md#reproduce). On each board, set `port` to its serial port and `peer_hex` to the other board's address. Run from the Desk Communicators directory in two terminals.

```sh
uv run --locked mpremote connect "$port" mount "$driver_dir/mount" \
  exec "peer_hex='$peer_hex'" run docs/experiments/scripts/direct_notices.py
```

The [script](scripts/direct_notices.py) uses channel 6 and draws the latest notice above the local controls. A radio acknowledgment is enough to show `Enviado` during this prototype. Confirm receipt on the other display. On startup, both boards select Timbre and have no stored notices.

## Result

Both boards started on Timbre. The serial logs showed `Yo atiendo` sent and received in both directions. Board B also sent `No puedo atender`, changed its topic to Almuerzo with a hold, and then sent `Ya puedo comer`. Board A reported receiving both notices. The test was launched from the host with the driver mounted over USB.

The user confirmed that the prototype worked on the physical boards. The next experiment is to make it start on power-up and try it from the intended rooms.
