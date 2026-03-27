import pyautogui
import time

print("Mova o mouse. Ctrl+C para sair.")

while True:
    x, y = pyautogui.position()
    r, g, b = pyautogui.pixel(x, y)
    print(f"X={x} Y={y} RGB=({r},{g},{b})", end="\r")
    time.sleep(0.2)
