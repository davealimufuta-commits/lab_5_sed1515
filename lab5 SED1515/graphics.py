import matplotlib.pyplot as plt

# Lecture du fichier log
temps = []
with open("log.txt", "r") as f:
    for line in f:
        # Chaque ligne est du type : "Essai : X secondes"
        try:
            valeur = int(line.strip().split(":")[1].split()[0])
            temps.append(valeur)
        except:
            pass  # ignorer les lignes mal formatées

# Vérification
print("Valeurs lues :", temps)

# Création de l’histogramme
plt.hist(temps, bins=range(min(temps), max(temps)+2), edgecolor="black", align="left")
plt.xlabel("Temps mesuré (secondes)")
plt.ylabel("Nombre d'essais")
plt.title("Précision de la perception du temps (jeu 15s)")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.show()