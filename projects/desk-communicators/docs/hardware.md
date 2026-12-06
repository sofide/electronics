# Hardware

| Item | Evidence | Status |
| --- | --- | --- |
| Board A | Fisa's previously used board, marked TTGO and V1.1 | Identified as the original ESP32 T-Display family by matching the physical evidence and references below |
| Board B | User reports the same physical markings as Board A. Linux identified a CP2104 bridge. | Matches the original ESP32 T-Display family, with PCB marking V1.1. USB and MicroPython console verified. |
| Development computer | Ubuntu 26.04.1 LTS, Git 2.53.0, Python 3.14.4, pipx available | Host tools are tracked in the project lockfile |
| 3D printer | User reports one available | Reserved for enclosure work |

## Board A physical observations

The user inspected the board and reported the front marking `TTGO` and PCB markings `V1.1`, `19-6-28`, and `XY-CP`. The board has a USB-C connector, a built-in TFT display, two front push buttons, one side push button, a two-pin battery connector, and unsoldered GPIO header positions.

Linux observed a Silicon Labs CP2104 USB-to-UART bridge (`10c4:ea60`), exposed as `/dev/ttyUSB0` during [experiment 001](experiments/001-usb-and-serial.md). The USB ID identifies the bridge. The product identification also uses the physical layout and the prior experiment code.

## Board A identification and documented pin assignments

The markings and layout match the original LILYGO TTGO T-Display family built around the ESP32. The user read the PCB revision directly from the board. The vendor calls its linked schematic V1.0, so the table records the original-family assignments and the subset corroborated by Fisa's experiments on this board. Confirm the labels on the physical headers before external wiring.

| Function | ESP32 pin | Evidence |
| --- | --- | --- |
| TFT SPI data to display (MOSI) | GPIO19 | LILYGO and Fisa |
| TFT SPI clock (SCK) | GPIO18 | LILYGO and Fisa |
| TFT chip select (CS) | GPIO5 | LILYGO and Fisa |
| TFT data/command (DC) | GPIO16 | LILYGO and Fisa |
| TFT reset (RST) | GPIO23 | LILYGO and Fisa |
| TFT backlight (BL) | GPIO4 | LILYGO and Fisa |
| Front button inputs | GPIO0 and GPIO35 | LILYGO and Fisa agree on the pair. Fisa's code reads both as active-low. Vendor sources differ on numbering. |
| I2C SDA and SCL | GPIO21 and GPIO22 | LILYGO reference |
| Battery sense and sense enable | GPIO34 and GPIO14, respectively | LILYGO reference |

LILYGO specifies a 1.14-inch, 240 × 135 ST7789V TFT driven by SPI and documents the full breakout in its pin diagram. Fisa's setup uses the `st7789` driver with dimensions 135 × 240 before rotation. The side button function was not tested on this unit.

## Firmware reference and verification status

Fisa's README uses Thonny with the MicroPython ESP32 interpreter and points to the third-party `st7789_mpy` image at `firmware/T-DISPLAY/firmware.bin`. The upstream README lists that image as MicroPython 1.20.0 built with ESP-IDF 4.4.4, a native `st7789` module, and bundled fonts. Fisa's examples configure SPI bus 1 at 30 MHz, polarity 1 and phase 1. Treat that speed as part of the reference setup. The driver maintainer documents SPI speed restrictions in other builds.

LILYGO's Arduino reference uses ESP32 Dev Module with PSRAM disabled and a 4 MB flash target. The vendor also lists a 16 MB variant. esptool identified Board A as an ESP32-D0WDQ6-V3 with 4 MiB of flash, and a full backup was verified. See [experiment 009](experiments/009-board-a-flash-backup.md). The original firmware reported MicroPython 1.17.0 (build `v1.17-231-g0892ebe09-dirty on 2021-12-12`) and identifies the machine as TTGO T-Display with ESP32. The `st7789` import succeeded and the `espnow` import failed. See [experiment 001](experiments/001-usb-and-serial.md). Board A now runs official MicroPython 1.29.0 with `espnow` available and the native `st7789` module absent. See [experiment 010](experiments/010-board-a-espnow-firmware.md).

## Board B observations

After opening the package, the user reported the same markings as Board A: `TTGO`, `V1.1`, `19-6-28`, and `XY-CP`. With Board B connected in place of Board A, Linux reported a CP2104 USB-to-UART bridge (`10c4:ea60`) on `/dev/ttyUSB0`. The matching markings and bridge support the same board family and PCB revision. The initial serial query reported MicroPython 1.17.0 with the same build string as Board A, `v1.17-231-g0892ebe09-dirty on 2021-12-12`. The `st7789` import succeeded and the `espnow` import failed. esptool identified an ESP32-D0WDQ6-V3 (chip revision v3.0) with 4 MiB of flash. After the [flash backup](experiments/005-board-b-flash-backup.md), Board B was upgraded to official MicroPython 1.29.0 (ESP32_GENERIC). Serial execution and the `espnow` import succeeded. The native `st7789` module is absent. The alternative `st7789py` driver displayed text when mounted over USB. See [experiment 006](experiments/006-board-b-espnow-firmware.md) and [experiment 007](experiments/007-board-b-display-driver.md).

## References

- [LILYGO product specifications, pin diagram, and schematic link](https://wiki.lilygo.cc/products/t-display-series/t-display/)
- [LILYGO original TTGO T-Display repository and pin table](https://github.com/Xinyuan-LilyGO/TTGO-T-Display#pinout)
- [Fisa's setup instructions](https://github.com/fisadev/micropython-lilygo-ttgo-experiments/blob/458b762/README.md)
- [Fisa's display and button configuration](https://github.com/fisadev/micropython-lilygo-ttgo-experiments/blob/458b762/ejemplos/cosas_basicas.py)
- [st7789_mpy firmware reference](https://github.com/russhughes/st7789_mpy#pre-compiled-firmware-files)
