from device_config import PEER_HEX, PEER_NAME
from direct_notices import start

start(
    PEER_HEX,
    PEER_NAME,
    top_gpio=35,
    flash_incoming=True,
    timed_rows=True,
    readable_pulses=True,
)
