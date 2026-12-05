from machine import Pin, SPI
from time import sleep

import st7789
import vga1_8x16 as font

backlight = Pin(4, Pin.OUT)
spi = SPI(1, baudrate=20000000, polarity=1, phase=1, sck=Pin(18), mosi=Pin(19))
display = st7789.ST7789(
    spi,
    135,
    240,
    reset=Pin(23, Pin.OUT),
    cs=Pin(5, Pin.OUT),
    dc=Pin(16, Pin.OUT),
    backlight=backlight,
    rotation=0,
)
display.init()
display.fill(st7789.BLUE)
display.text(font, "Hola", 20, 40, st7789.WHITE, st7789.BLUE)
backlight.on()
print("Drawn once")

try:
    for cycle in range(3):
        sleep(5)
        backlight.off()
        print("Backlight off")
        sleep(3)
        backlight.on()
        print("Backlight on")
finally:
    backlight.on()
