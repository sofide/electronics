import os
import sys

print(sys.implementation)
print(os.uname())

for name in ("st7789", "espnow"):
    try:
        __import__(name)
        print(name, "available")
    except ImportError:
        print(name, "unavailable")
