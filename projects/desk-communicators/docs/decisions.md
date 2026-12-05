# Design decisions

| Topic | Status | Rationale |
| --- | --- | --- |
| USB power for initial experiments | Initial scope | Use the host connection for power and data while learning the board. |
| MicroPython for Desk Communicators | Initial choice | The previously tested board may already have MicroPython installed. Its interactive console lets us run small hardware experiments and build on the existing display and button examples. PlatformIO with Arduino and C++ remains an alternative if a required feature is unavailable. |
| ESP-NOW | Candidate | It supports direct device-to-device communication on the same Wi-Fi channel. Evaluate it after both boards work over USB. Compare with local Wi-Fi if network integration becomes important. |
| First program uses serial output | Proposed experiment | A periodic counter provides feedback without display setup or GPIO wiring. |

[Espressif ESP-NOW documentation](https://docs.espressif.com/projects/arduino-esp32/en/latest/libraries/espnow.html)

[Previous MicroPython experiments](https://github.com/fisadev/micropython-lilygo-ttgo-experiments/tree/458b762)

## Firmware candidate for ESP-NOW

Both original MicroPython 1.17.0 images provide the native `st7789` driver and lack the `espnow` module. Evaluate an official `ESP32_GENERIC` MicroPython build on Board B first. Verify its flash capacity and save a local backup of the existing flash before replacing the firmware. Confirm the serial console and `espnow` import on Board B, then test display support separately with a MicroPython ST7789 driver that documents the original 135 × 240 T-Display. Leave Board A available as the original working reference during this evaluation.

- [Official MicroPython ESP32 firmware](https://micropython.org/download/ESP32_GENERIC/)
- [MicroPython ESP-NOW documentation](https://docs.micropython.org/en/latest/library/espnow.html)
- [MicroPython ST7789 driver and T-Display examples](https://github.com/russhughes/st7789py_mpy)

Board B booted the official MicroPython 1.29.0 image and imported `espnow`. The `st7789py` driver displayed text on the same firmware when mounted over USB. See [experiment 006](experiments/006-board-b-espnow-firmware.md) and [experiment 007](experiments/007-board-b-display-driver.md).
