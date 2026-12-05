# Experiment 003 — Built-in buttons

## Prediction

Each input should read 1 at rest and 0 while its button is pressed.

## Procedure

Run a RAM-only script over USB with GPIO0 and GPIO35 configured as inputs, using the [documented onboard pin assignments](../hardware.md). Sample both every 10 ms and print the pair only when it changes. Press and release the two front buttons separately.

## Reproduce

Run from the Desk Communicators project directory. Replace `/dev/ttyUSB0` if your board has a different port.

Start the 70-second observation and press each button after the Ready message using [`read_buttons.py`](scripts/read_buttons.py).

```sh
uv run --locked mpremote connect /dev/ttyUSB0 run docs/experiments/scripts/read_buttons.py
```

## Result

Both inputs started at `(1, 1)`. The serial output showed four `(1, 0)` presses on GPIO35 and four `(0, 1)` presses on GPIO0, each returning to `(1, 1)` on release. This confirms active-low behavior for both buttons. The polling interval was not chosen to measure contact bounce.
