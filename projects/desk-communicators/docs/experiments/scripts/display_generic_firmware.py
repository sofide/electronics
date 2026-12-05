import espnow
import st7789py
import tft_config
import vga1_8x16 as font

display = tft_config.config(tft_config.TALL)
display.fill(st7789py.BLUE)
display.text(font, "Hola", 20, 40, st7789py.WHITE, st7789py.BLUE)

print("Display draw completed")
print("ESP-NOW module available")
