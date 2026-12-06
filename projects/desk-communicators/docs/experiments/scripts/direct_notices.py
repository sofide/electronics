from binascii import unhexlify
from machine import Pin
from time import sleep_ms, ticks_diff, ticks_ms

import espnow
import network
import st7789py as lcd
import tft_config
import vga1_8x16 as font

TOPICS = ("Timbre", "Almuerzo")
NOTICES = (
    ("Yo atiendo", ("Yo atiendo",)),
    ("No puedo atender", ("No puedo", "atender")),
    ("Ya puedo comer", ("Ya puedo", "comer")),
    ("Me demoro", ("Me demoro",)),
)
DEBOUNCE_MS = 35
HOLD_MS = 650
PACKET_PREFIX = b"desk-notice:"


class Button:
    def __init__(self, gpio):
        self.pin = Pin(gpio, Pin.IN)
        self.raw = self.pressed = self.pin.value() == 0
        self.changed_at = ticks_ms()

    def update(self, now):
        pressed = self.pin.value() == 0
        if pressed != self.raw:
            self.raw = pressed
            self.changed_at = now
        if pressed != self.pressed and ticks_diff(now, self.changed_at) >= DEBOUNCE_MS:
            self.pressed = pressed
            return pressed
        return None


def draw(display, topic, status, notice):
    display.fill(lcd.BLACK)
    display.text(font, TOPICS[topic], 8, 4, lcd.CYAN, lcd.BLACK)
    display.text(font, "Mant. izq: tema", 112, 4, lcd.WHITE, lcd.BLACK)
    display.hline(8, 25, 224, lcd.WHITE)
    display.text(font, status, 8, 34, lcd.CYAN, lcd.BLACK)
    display.text(font, notice, 8, 55, lcd.WHITE, lcd.BLACK)

    for button, x in enumerate((4, 122)):
        _, lines = NOTICES[2 * topic + button]
        display.fill_rect(x, 84, 114, 46, lcd.BLUE)
        for row, line in enumerate(lines):
            text_x = x + (114 - 8 * len(line)) // 2
            display.text(font, line, text_x, 91 + 16 * row, lcd.WHITE, lcd.BLUE)


def send_notice(radio, peer, notice_id):
    text, _ = NOTICES[notice_id]
    packet = PACKET_PREFIX + bytes((notice_id,))
    if radio.send(peer, packet, True):
        print("Sent:", text)
        return "Enviado", text

    print("No radio acknowledgment:", text)
    return "Sin confirmacion", text


def run(display, radio, peer):
    buttons = Button(0), Button(35)
    topic = 0
    status, notice = "Avisos", "Sin avisos aun"
    left_started = None
    draw(display, topic, status, notice)
    print("Ready:", TOPICS[topic])

    while True:
        redraw = False
        sender, packet = radio.recv(0)
        if (
            sender == peer
            and len(packet) == len(PACKET_PREFIX) + 1
            and packet.startswith(PACKET_PREFIX)
            and packet[-1] < len(NOTICES)
        ):
            notice, _ = NOTICES[packet[-1]]
            status = "Recibido"
            print("Received:", notice)
            redraw = True

        now = ticks_ms()
        left_event = buttons[0].update(now)
        right_event = buttons[1].update(now)
        if left_event is True:
            left_started = now
        if left_started is not None and ticks_diff(now, left_started) >= HOLD_MS:
            topic = 1 - topic
            left_started = None
            print("Topic:", TOPICS[topic])
            redraw = True
        if left_event is False and left_started is not None:
            left_started = None
            status, notice = send_notice(radio, peer, 2 * topic)
            redraw = True
        if right_event is False:
            status, notice = send_notice(radio, peer, 2 * topic + 1)
            redraw = True

        if redraw:
            draw(display, topic, status, notice)
        sleep_ms(10)


peer = unhexlify(peer_hex)
display = tft_config.config(tft_config.WIDE)
station = network.WLAN(network.WLAN.IF_STA)
station.active(True)
station.config(channel=6)
radio = espnow.ESPNow()
radio.active(True)
try:
    radio.add_peer(peer, channel=6)
    run(display, radio, peer)
finally:
    radio.active(False)
    station.active(False)
