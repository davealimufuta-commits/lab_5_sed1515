from machine import Pin, I2C
import time

# Initialisation I2C (RTC DS3231 sur GPIO14=SDA, GPIO15=SCL)
i2c = I2C(1, sda=Pin(14), scl=Pin(15))

# Conversion BCD → entier
def bcd_to_int(bcd):
    return (bcd >> 4) * 10 + (bcd & 0x0F)

# Lecture des secondes RTC
def read_seconds():
    sec = i2c.readfrom_mem(0x68, 0x00, 1)
    return bcd_to_int(sec[0])

# Bouton sur GPIO10 avec pull-down
button = Pin(10, Pin.IN, Pin.PULL_DOWN)

# Ouvrir le fichier log une seule fois
log = open("log.txt", "a")

print("=== Jeu de perception du temps ===")
print("Appuie sur le bouton pour commencer un essai...")

try:
    while True:
        # Attente du premier appui
        while button.value() == 0:
            pass
        start = read_seconds()
        print("Début du jeu ! Compte 15 secondes...")

        # Attendre que le bouton soit relâché
        while button.value() == 1:
            pass

        # Attente du deuxième appui
        while button.value() == 0:
            pass
        end = read_seconds()

        # Calcul du temps écoulé (gestion du passage 59 → 0)
        elapsed = (end - start) % 60

        # Affichage et enregistrement
        print("Temps mesuré :", elapsed, "secondes")
        log.write(f"Essai : {elapsed} secondes\n")
        log.flush()

        # Attendre que le bouton soit relâché avant de recommencer
        while button.value() == 1:
            pass

        print("\nNouvel essai : appuie sur le bouton pour recommencer...")

finally:
    # Fermer le fichier proprement si on interrompt le programme
    log.close()