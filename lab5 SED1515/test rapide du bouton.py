from machine import Pin
import time

button = Pin(10, Pin.IN, Pin.PULL_DOWN)

while True:
    print("Valeur du bouton :", button.value())
    time.sleep(0.5)