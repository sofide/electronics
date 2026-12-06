import espnow
import network

station = network.WLAN(network.WLAN.IF_STA)
station.active(True)
station.config(channel=6)

radio = espnow.ESPNow()
radio.active(True)
try:
    print("Ready:", station.config("mac").hex())
    sender, message = radio.recv(20000)
    if message != b"Hola":
        raise RuntimeError("Expected Hola within 20 seconds")
    print("Received:", message.decode())
finally:
    radio.active(False)
    station.active(False)
