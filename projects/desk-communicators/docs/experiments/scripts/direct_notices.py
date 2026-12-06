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
ALERT_PHASE_MS = 750
ALERT_PHASES = 4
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


def draw_mark(display, x, y, positive, large=False):
    color = lcd.GREEN if positive else lcd.RED
    size = 14 if large else 8
    if positive:
        display.line(x, y, x + size // 3, y + size // 3, color)
        display.line(x + size // 3, y + size // 3, x + size, y - size // 2, color)
    else:
        display.fill_rect(x, y, size, 2, color)


def draw_rows(display, topic, peer_name, received, sent, send_failed):
    display.fill(lcd.BLACK)
    display.text(font, "Enviar: " + TOPICS[topic], 8, 5, lcd.CYAN, lcd.BLACK)

    for label, notice_id, y in ((peer_name, received, 28), ("Yo", sent, 81)):
        display.hline(8, y - 5, 184, lcd.WHITE)
        display.text(font, label, 8, y, lcd.CYAN, lcd.BLACK)
        if notice_id is None:
            display.text(font, "Sin avisos", 24, y + 21, lcd.WHITE, lcd.BLACK)
        else:
            draw_mark(display, 8, y + 29, notice_id % 2 == 0)
            display.text(font, NOTICES[notice_id][0], 24, y + 21, lcd.WHITE, lcd.BLACK)

    if send_failed:
        display.text(font, "Sin confirmacion", 48, 81, lcd.RED, lcd.BLACK)

    for y, positive in ((4, True), (69, False)):
        display.fill_rect(203, y, 33, 62, lcd.BLUE)
        draw_mark(display, 212, y + 31, positive, large=True)


def draw_incoming_alert(display, peer_name, notice_id):
    positive = notice_id % 2 == 0
    background = lcd.color565(18, 103, 52) if positive else lcd.color565(152, 31, 46)
    display.fill(background)
    for text, y in ((peer_name, 35), (NOTICES[notice_id][0], 66)):
        x = (240 - 8 * len(text)) // 2
        display.text(font, text, x, y, lcd.WHITE, background)


def choose_buttons(display, buttons):
    display.fill(lcd.BLACK)
    display.text(font, "Toca el boton de arriba", 8, 48, lcd.WHITE, lcd.BLACK)
    print("Calibrate: press the upper button")
    while True:
        now = ticks_ms()
        for index, button in enumerate(buttons):
            if button.update(now) is True:
                while button.update(ticks_ms()) is not False:
                    sleep_ms(10)
                print("Upper GPIO:", (0, 35)[index])
                return buttons[index], buttons[1 - index]
        sleep_ms(10)


def send_notice(radio, peer, notice_id):
    text, _ = NOTICES[notice_id]
    packet = PACKET_PREFIX + bytes((notice_id,))
    if radio.send(peer, packet, True):
        print("Sent:", text)
        return "Enviado", text

    print("No radio acknowledgment:", text)
    return "Sin confirmacion", text


def run(display, radio, peer, peer_name, top_gpio, flash_incoming):
    buttons = Button(0), Button(35)
    if peer_name and top_gpio == 35:
        buttons = buttons[1], buttons[0]
    elif peer_name and top_gpio is None:
        buttons = choose_buttons(display, buttons)
    received = sent = None
    send_failed = False
    alert_started = alert_phase = None
    topic = 0
    status, notice = "Avisos", "Sin avisos aun"
    left_started = None
    if peer_name:
        draw_rows(display, topic, peer_name, received, sent, send_failed)
    else:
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
            received = packet[-1]
            notice, _ = NOTICES[received]
            status = "Recibido"
            print("Received:", notice)
            if peer_name and flash_incoming:
                alert_started = ticks_ms()
                alert_phase = None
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
            notice_id = 2 * topic
            status, notice = send_notice(radio, peer, notice_id)
            send_failed = status != "Enviado"
            if not send_failed:
                sent = notice_id
            redraw = True
        if right_event is False:
            notice_id = 2 * topic + 1
            status, notice = send_notice(radio, peer, notice_id)
            send_failed = status != "Enviado"
            if not send_failed:
                sent = notice_id
            redraw = True

        if alert_started is not None:
            phase = ticks_diff(now, alert_started) // ALERT_PHASE_MS
            if phase != alert_phase:
                alert_phase = phase
                redraw = True
            if phase >= ALERT_PHASES:
                alert_started = None
                print("Alert complete")

        if redraw:
            if alert_started is not None and alert_phase % 2 == 0:
                draw_incoming_alert(display, peer_name, received)
            elif peer_name:
                draw_rows(display, topic, peer_name, received, sent, send_failed)
            else:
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
    run(
        display,
        radio,
        peer,
        globals().get("peer_name"),
        globals().get("top_gpio"),
        globals().get("flash_incoming", False),
    )
finally:
    radio.active(False)
    station.active(False)
