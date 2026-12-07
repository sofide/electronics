from binascii import unhexlify
from machine import Pin
from os import urandom
from time import sleep_ms, ticks_add, ticks_diff, ticks_ms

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
PING = b"desk-ping:"
PONG = b"desk-pong:"
ONLINE_CHECK_MS = 600000
RETRY_CHECK_MS = 5000
REPLY_TIMEOUT_MS = 1000
TOKEN_SIZE = 4


class Presence:
    def __init__(self, radio, peer, now):
        self.radio = radio
        self.peer = peer
        self.next_probe = now
        self.pending = None
        self.offline = False
        self.known_online = False
        self.misses = 0

    def send(self, packet):
        try:
            self.radio.send(self.peer, packet, False)
        except OSError:
            # A probe that could not be queued expires like any missing reply.
            pass

    def receive(self, packet, now):
        if packet.startswith(PING) and len(packet) == len(PING) + TOKEN_SIZE:
            self.send(PONG + packet[-TOKEN_SIZE:])
        elif self.pending is not None and packet == PONG + self.pending:
            self.pending = None
            self.misses = 0
            self.next_probe = ticks_add(now, ONLINE_CHECK_MS)
            if self.offline or not self.known_online:
                print("Peer online")
            self.offline = False
            self.known_online = True

    def check_soon(self, now):
        if self.pending is None:
            self.next_probe = now

    def update(self, now):
        if self.pending is not None and ticks_diff(now, self.reply_deadline) >= 0:
            self.pending = None
            if not self.offline:
                self.misses += 1
                if self.misses == 2:
                    self.offline = True
                    print("Peer offline")

        if self.pending is None and ticks_diff(now, self.next_probe) >= 0:
            self.pending = urandom(TOKEN_SIZE)
            self.reply_deadline = ticks_add(now, REPLY_TIMEOUT_MS)
            self.next_probe = ticks_add(now, RETRY_CHECK_MS)
            self.send(PING + self.pending)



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


def draw_rail(display):
    for y, positive in ((4, True), (69, False)):
        display.fill_rect(203, y, 33, 62, lcd.color565(38, 53, 62))
        draw_mark(display, 212, y + 31, positive, large=True)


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

    draw_rail(display)


def age_label(now, timestamp):
    if timestamp is None:
        return ""
    minutes = max(0, ticks_diff(now, timestamp)) // 60000
    if minutes == 0:
        return "Ahora"
    if minutes < 60:
        return "Hace %d min" % minutes
    return "Hace %d h" % (minutes // 60)


def notice_background(notice_id, is_latest, failed=False):
    if failed:
        return lcd.color565(138, 204, 232)
    if notice_id is None:
        return lcd.color565(27, 36, 43)
    if notice_id % 2 == 0:
        return lcd.color565(18, 103, 52) if is_latest else lcd.color565(38, 64, 51)
    return lcd.color565(152, 31, 46) if is_latest else lcd.color565(77, 44, 50)


def draw_age(display, row, age, background, foreground, compact=False):
    y = 31 + 54 * row
    left = 137 if compact else 97
    if compact and age.startswith("Hace "):
        age = age[5:]
    display.fill_rect(left, y, 193 - left, 16, background)
    if age:
        display.text(font, age, 193 - 8 * len(age), y, foreground, background)


def draw_peer_heading(display, peer_name, age, background, offline):
    display.fill_rect(4, 26, 194, 22, background)
    display.text(font, peer_name, 9, 29, lcd.WHITE, background)
    if offline:
        display.text(font, "Sin red", 14 + 8 * len(peer_name), 29, lcd.CYAN, background)
    draw_age(display, 0, age, background, lcd.WHITE, compact=offline)


def draw_timed_rows(display, topic, peer_name, received, sent, ages, latest, send_failed, offline=False):
    display.fill(lcd.BLACK)
    display.text(font, "Enviar: " + TOPICS[topic], 8, 5, lcd.CYAN, lcd.BLACK)

    for row, (name, notice_id, age) in enumerate(zip((peer_name, "Yo"), (received, sent), ages)):
        y = 26 + 54 * row
        failed = row == 1 and send_failed
        background = notice_background(notice_id, row == latest, failed)
        foreground = lcd.BLACK if failed else lcd.WHITE
        display.fill_rect(4, y, 194, 50, background)
        if row == 0:
            draw_peer_heading(display, peer_name, age, background, offline)
        else:
            display.text(font, name, 9, y + 3, foreground, background)
            draw_age(display, row, age, background, foreground)
        message = "Sin avisos" if notice_id is None else NOTICES[notice_id][0]
        if failed:
            display.text(font, "No se pudo enviar", 9, y + 18, foreground, background)
            display.text(font, message, 9, y + 34, foreground, background)
        else:
            if notice_id is not None:
                draw_mark(display, 10, y + 34, notice_id % 2 == 0)
            display.text(font, message, 26, y + 26, foreground, background)

    draw_rail(display)


def draw_incoming_alert(display, peer_name, notice_id, white_background=False):
    positive = notice_id % 2 == 0
    color = lcd.color565(18, 103, 52) if positive else lcd.color565(152, 31, 46)
    foreground, background = (color, lcd.WHITE) if white_background else (lcd.WHITE, color)
    display.fill(background)
    for text, y in ((peer_name, 35), (NOTICES[notice_id][0], 66)):
        x = (240 - 8 * len(text)) // 2
        display.text(font, text, x, y, foreground, background)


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


def run(display, radio, peer, peer_name, top_gpio, flash_incoming, timed_rows, readable_pulses):
    buttons = Button(0), Button(35)
    if peer_name and top_gpio == 35:
        buttons = buttons[1], buttons[0]
    elif peer_name and top_gpio is None:
        buttons = choose_buttons(display, buttons)
    received = sent = None
    received_at = sent_at = latest = None
    ages = ("", "")
    presence = Presence(radio, peer, ticks_ms()) if timed_rows else None
    send_failed = False
    alert_started = alert_phase = None
    phase_ms, phase_count = (500, 8) if readable_pulses else (ALERT_PHASE_MS, ALERT_PHASES)
    topic = 0
    status, notice = "Avisos", "Sin avisos aun"
    left_started = None
    if timed_rows:
        draw_timed_rows(display, topic, peer_name, received, sent, ages, latest, send_failed)
    elif peer_name:
        draw_rows(display, topic, peer_name, received, sent, send_failed)
    else:
        draw(display, topic, status, notice)
    print("Ready:", TOPICS[topic])

    while True:
        redraw = False
        sender, packet = radio.recv(0)
        was_offline = presence is not None and presence.offline
        if presence is not None and sender == peer:
            presence.receive(packet, ticks_ms())
        if (
            sender == peer
            and len(packet) == len(PACKET_PREFIX) + 1
            and packet.startswith(PACKET_PREFIX)
            and packet[-1] < len(NOTICES)
        ):
            received = packet[-1]
            received_at = ticks_ms()
            latest = 0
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
            if send_failed and presence is not None:
                presence.check_soon(ticks_ms())
            if timed_rows or not send_failed:
                sent = notice_id
                sent_at = ticks_ms()
                latest = 1
            redraw = True
        if right_event is False:
            notice_id = 2 * topic + 1
            status, notice = send_notice(radio, peer, notice_id)
            send_failed = status != "Enviado"
            if send_failed and presence is not None:
                presence.check_soon(ticks_ms())
            if timed_rows or not send_failed:
                sent = notice_id
                sent_at = ticks_ms()
                latest = 1
            redraw = True

        previous_ages = ages
        if presence is not None:
            clock = ticks_ms()
            presence.update(clock)
            ages = age_label(clock, received_at), age_label(clock, sent_at)
        offline = presence is not None and presence.offline

        if alert_started is not None:
            phase = ticks_diff(now, alert_started) // phase_ms
            if phase != alert_phase:
                alert_phase = phase
                redraw = True
                if timed_rows and phase < phase_count:
                    if phase % 2 == 0 or readable_pulses:
                        draw_incoming_alert(display, peer_name, received, white_background=phase % 2 == 1)
                    else:
                        display.fill(lcd.WHITE)
            if phase >= phase_count:
                alert_started = None
                print("Alert complete")

        if redraw:
            if timed_rows:
                if alert_started is None:
                    draw_timed_rows(display, topic, peer_name, received, sent, ages, latest, send_failed, offline)
            elif alert_started is not None and alert_phase % 2 == 0:
                draw_incoming_alert(display, peer_name, received)
            elif peer_name:
                draw_rows(display, topic, peer_name, received, sent, send_failed)
            else:
                draw(display, topic, status, notice)
        elif timed_rows and alert_started is None:
            if offline != was_offline:
                background = notice_background(received, latest == 0)
                draw_peer_heading(display, peer_name, ages[0], background, offline)
            elif ages[0] != previous_ages[0]:
                background = notice_background(received, latest == 0)
                draw_age(display, 0, ages[0], background, lcd.WHITE, compact=offline)
            if ages[1] != previous_ages[1]:
                background = notice_background(sent, latest == 1, send_failed)
                foreground = lcd.BLACK if send_failed else lcd.WHITE
                draw_age(display, 1, ages[1], background, foreground)
        sleep_ms(10)


def start(peer_hex, peer_name=None, top_gpio=None, flash_incoming=False, timed_rows=False, readable_pulses=False):
    peer = unhexlify(peer_hex)
    display = tft_config.config(tft_config.WIDE)
    station = network.WLAN(network.WLAN.IF_STA)
    station.active(True)
    station.config(channel=6)
    radio = espnow.ESPNow()
    radio.active(True)
    try:
        radio.add_peer(peer, channel=6)
        run(display, radio, peer, peer_name, top_gpio, flash_incoming, timed_rows, readable_pulses)
    finally:
        radio.active(False)
        station.active(False)


if "peer_hex" in globals():
    start(
        peer_hex,
        globals().get("peer_name"),
        globals().get("top_gpio"),
        globals().get("flash_incoming", False),
        globals().get("timed_rows", False),
        globals().get("readable_pulses", False),
    )
