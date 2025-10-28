from machine import Pin, I2C
i2c = I2C(1, sda=Pin(14), scl=Pin(15))
appareils = i2c.scan()
for d in appareils:
	print("0x{:02x}".format(d))
#Lecture/ecriture dans la memoire de DS3231
donnée = i2c.readfrom_mem(0x68,0x00, 1)
print("Donnée:", donnée)

date = i2c.writeto_mem(0x68, 0x00, b"\x15\x14\x03\x02\x10\x10\x23")
#Ecriture dans un fichier log

log = open("log.txt", "a")
log.write("Bonjour le Monde!\n")
