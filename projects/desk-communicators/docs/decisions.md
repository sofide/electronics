# Design decisions

| Topic | Status | Rationale |
| --- | --- | --- |
| USB power for initial experiments | Initial scope | Use the host connection for power and data while learning the board. |
| PlatformIO with Arduino and C++ | Candidate | A project-local build configuration and a small Arduino program may suit the first milestone. Compare with Arduino CLI and ESP-IDF after identifying the board. |
| ESP-NOW | Candidate | It supports direct device-to-device communication on the same Wi-Fi channel. Evaluate it after both boards work over USB. Compare with local Wi-Fi if network integration becomes important. |
| First program uses serial output | Proposed experiment | A periodic counter provides feedback without display setup or GPIO wiring. |

[Espressif ESP-NOW documentation](https://docs.espressif.com/projects/arduino-esp32/en/latest/libraries/espnow.html)
