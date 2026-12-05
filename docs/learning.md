# Learning notes

## USB and serial communication

USB can supply power and carry data. A charge-only cable can power the board while preventing the host from detecting it. Linux USB enumeration is the host recognizing the attached device and reading descriptors such as its vendor and product IDs.

A serial port presents a stream of bytes. Depending on the hardware, it may be exposed by a USB-to-UART bridge or by the microcontroller through USB. The printed output gives us a way to observe firmware behavior from the computer.

## Build, upload, and monitor

Building compiles and links the program for the target microcontroller and produces a firmware image. Uploading uses the board's programming interface to write the image into flash, the nonvolatile memory that holds it across power cycles. Monitoring reads what the running firmware sends. Each step gives separate evidence about the toolchain, connection, or program.
