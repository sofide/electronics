# Experiment 002 — LCD image and backlight

## Prediction

If the backlight goes off and comes back on, the text should reappear without a second draw.

## Setup and procedure

Board A ran its existing MicroPython firmware, with USB power and no external wiring. Using the [documented onboard pin assignments](../hardware.md), the RAM-only script initialized the ST7789 over SPI bus 1 at 20 MHz, polarity 1 and phase 1. It filled the screen blue and drew white text once using the bundled `vga1_8x16` font. It then cycled the backlight on GPIO4 three times, with five seconds on and three seconds off, and ended with the light on.

## Reproduce

Run from the Desk Communicators project directory. Replace `/dev/ttyUSB0` if your board has a different port.

Start the demonstration with the display in view using [`display_backlight.py`](scripts/display_backlight.py).

```sh
uv run --locked mpremote connect /dev/ttyUSB0 run docs/experiments/scripts/display_backlight.py
```

## Result

The serial log recorded the single draw and all three backlight cycles. The user confirmed that the text reappeared. The screen retained the drawn image across changes to the backlight. The next experiment is to observe built-in button presses separately.
