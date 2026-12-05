# Design decisions

| Topic | Status | Rationale |
| --- | --- | --- |
| USB power for initial experiments | Initial scope | Use the host connection for power and data while learning the board. |
| MicroPython for Desk Communicators | Initial choice | The previously tested board may already have MicroPython installed. Its interactive console lets us run small hardware experiments and build on the existing display and button examples. PlatformIO with Arduino and C++ remains an alternative if a required feature is unavailable. |
| ESP-NOW | Candidate | It supports direct device-to-device communication on the same Wi-Fi channel. Evaluate it after both boards work over USB. Compare with local Wi-Fi if network integration becomes important. |
| First program uses serial output | Proposed experiment | A periodic counter provides feedback without display setup or GPIO wiring. |

[Espressif ESP-NOW documentation](https://docs.espressif.com/projects/arduino-esp32/en/latest/libraries/espnow.html)

[Previous MicroPython experiments](https://github.com/fisadev/micropython-lilygo-ttgo-experiments/tree/458b762)
