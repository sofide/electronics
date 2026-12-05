# Desk Communicators

A learning project to build two wireless desktop devices for sending preset messages and replies between rooms. Each device will be able to send and receive. The initial prototypes will use USB power and the boards' built-in controls.

Board A is an original TTGO T-Display with a V1.1 PCB marking. USB and serial execution are verified. The next experiment is to exercise the built-in display and buttons. Board B remains to be identified.

- [Hardware inventory and identification](docs/hardware.md)
- [Learning notes](docs/learning.md)
- [Design decisions](docs/decisions.md)
- [Roadmap](docs/roadmap.md)
- [Experiment 001: USB and serial firmware](docs/experiments/001-usb-and-serial.md)

## Host tools

Use uv to install the locked host dependencies and run mpremote from this directory.

```sh
uv sync --locked
uv run --locked mpremote --version
```
