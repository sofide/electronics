from machine import Pin
from time import sleep_ms, ticks_diff, ticks_ms

button_0 = Pin(0, Pin.IN)
button_35 = Pin(35, Pin.IN)
previous = (button_0.value(), button_35.value())
print("Ready: GPIO0, GPIO35 =", previous)

start = ticks_ms()
while ticks_diff(ticks_ms(), start) < 70000:
    current = (button_0.value(), button_35.value())
    if current != previous:
        print(ticks_diff(ticks_ms(), start), "ms:", current)
        previous = current
    sleep_ms(10)

print("Button observation complete")
