from binascii import unhexlify
from machine import Pin
from time import sleep_ms, ticks_diff, ticks_ms

import espnow
import network
import st7789py
import tft_config
import vga1_8x16 as font

MESSAGES = ("Hola", "Hasta luego")
TOGGLE = b"desk-display:toggle"
DEBOUNCE_MS = 35

peer = unhexlify(peer_hex)
display = tft_config.config(tft_config.WIDE)
buttons = (Pin(0, Pin.IN), Pin(35, Pin.IN))
station = network.WLAN(network.WLAN.IF_STA)
station.active(True)
station.config(channel=6)
radio = espnow.ESPNow()
radio.active(True)


def draw(index, source):
    message = MESSAGES[index]
    display.fill(st7789py.BLUE)
    display.text(font, message, 20, 40, st7789py.WHITE, st7789py.BLUE)
    print(source, message)


def button_pressed():
    return buttons[0].value() == 0 or buttons[1].value() == 0


try:
    radio.add_peer(peer, channel=6)
    index = 0
    draw(index, "Ready:")
    raw_pressed = stable_pressed = button_pressed()
    last_change = ticks_ms()
    while True:
        sender, packet = radio.recv(0)
        if sender == peer and packet == TOGGLE:
            index ^= 1
            draw(index, "Radio:")

        pressed = button_pressed()
        now = ticks_ms()
        if pressed != raw_pressed:
            raw_pressed = pressed
            last_change = now
        if pressed != stable_pressed and ticks_diff(now, last_change) >= DEBOUNCE_MS:
            stable_pressed = pressed
            if stable_pressed:
                if radio.send(peer, TOGGLE, True):
                    index ^= 1
                    draw(index, "Button:")
                else:
                    print("Button: no radio acknowledgment")
        sleep_ms(10)
finally:
    radio.active(False)
    station.active(False)
