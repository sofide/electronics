from binascii import unhexlify

import espnow
import network

peer = unhexlify(peer_hex)
station = network.WLAN(network.WLAN.IF_STA)
station.active(True)
station.config(channel=6)

radio = espnow.ESPNow()
radio.active(True)
try:
    radio.add_peer(peer, channel=6)
    acknowledged = radio.send(peer, b"Hola", True)
    print("Radio acknowledged:", acknowledged)
    if not acknowledged:
        raise RuntimeError("The peer did not acknowledge the packet")
finally:
    radio.active(False)
    station.active(False)
