# Experiment 008 — Board A startup script

## Goal

Identify and preserve the script that runs when Board A starts.

## Reproduce

Connect only Board A. From the project directory, substitute the confirmed serial port and an existing private directory outside the repository. Opening the serial console can interrupt the animation.

```sh
uv run --locked mpremote connect /dev/ttyUSB0 fs ls
uv run --locked mpremote connect /dev/ttyUSB0 fs cp :main.py /path/to/private/backup/main.py
```

Compare the local copy with [Fisa's Matrix example](https://github.com/fisadev/micropython-lilygo-ttgo-experiments/blob/458b762/ejemplos/matrix.py).

## Result

The user observed falling Matrix-style symbols at boot. The root listing contained `boot.py` (139 bytes) and `main.py` (2,041 bytes). The private copy of `main.py` matched the reference Matrix example byte for byte. The board filesystem was only read.

The next step is a full flash backup of Board A before any firmware replacement.
