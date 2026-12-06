# Experiment 018 — Autonomous startup

## Goal

Run the two communicators from USB power alone. MicroPython runs `main.py` when it starts normally. The entry point imports the saved display driver and notice application from the board filesystem.

## Install

Use the [pinned driver checkout from experiment 007](007-board-b-display-driver.md#reproduce) to prepare the three driver, configuration, and font files locally. Use the [station address query from experiment 012](012-synced-displays.md#reproduce) to identify each board. Confirm the destination port before each installation. Inspect its root directory with `mpremote fs ls` and preserve any existing application files before replacing them.

For each board, save a local configuration file outside the repository. Put the other board's 12-digit station address and the name to show in the incoming row in the file.

```python
PEER_HEX = "001122334455"
PEER_NAME = "Peer"
```

From the project directory, set `port`, `driver_dir`, and `config_path` to the serial port, prepared driver directory from experiment 007, and local configuration file. The tested orientation uses GPIO35 as the upper button.

```sh
uv run --locked mpremote connect "$port" fs cp "$driver_dir/mount/st7789py.py" :st7789py.py
uv run --locked mpremote connect "$port" fs cp "$driver_dir/mount/tft_config.py" :tft_config.py
uv run --locked mpremote connect "$port" fs cp "$driver_dir/mount/vga1_8x16.py" :vga1_8x16.py
uv run --locked mpremote connect "$port" fs cp docs/experiments/scripts/direct_notices.py :direct_notices.py
uv run --locked mpremote connect "$port" fs cp "$config_path" :device_config.py
uv run --locked mpremote connect "$port" fs cp device/main.py :main_pending.py
uv run --locked mpremote connect "$port" exec "from direct_notices import start; from device_config import PEER_HEX, PEER_NAME; print('Imports OK')"
uv run --locked mpremote connect "$port" exec "import os; os.rename('/main_pending.py', '/main.py')"
```

After configuring both boards, disconnect and reconnect their USB power. Each should open on Timbre with empty rows. Send a notice in each direction. The application and peer configuration survive power cycles, but notice history is held in memory and clears at startup.

## Result

Both boards' application files were checked by SHA-256 before enabling startup. The display driver, app, and local configuration imported successfully. After a hardware reset of each board, a passive serial monitor reported `Ready: Timbre` from both. No host directory was mounted. Range and usability from separate rooms remain to be tested.
