# Hardware

| Item | Evidence | Status |
| --- | --- | --- |
| Board A | User reports a TTGO T-Display board with a built-in screen and buttons | Model and PCB revision pending |
| Board B | User reports a second board of the same apparent family | Identify independently before two-board experiments |
| Development computer | Ubuntu 26.04.1 LTS, Git 2.53.0, Python 3.14.4, pipx available | PlatformIO, Arduino CLI, and esptool were not found on PATH during the initial check |
| 3D printer | User reports one available | Reserved for enclosure work |

For each board, record the front and rear markings, module markings if visible, and USB vendor and product IDs. Match the board layout and PCB revision to the manufacturer's documentation. A USB identifier may describe a USB-to-serial bridge, so use it together with visual evidence. If the revision remains ambiguous, record that explicitly.

The controller, display interface, pin assignments, and pin voltage limits for the physical units are pending verification.

- [LILYGO T-Display documentation](https://wiki.lilygo.cc/products/t-display-series/t-display/)
- [LILYGO T-Display-S3 documentation](https://wiki.lilygo.cc/products/t-display-series/t-display-s3/)
