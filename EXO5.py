# Écrire des notes
with open("notes.txt", "w") as f:
    f.write("12\n14\n10\n8\n")

# Lire les notes
with open("notes.txt", "r") as f:
    notes = f.readlines()

# Calcul moyenne
total = 0

for n in notes:
    total += float(n)

moy = total / len(notes)

# Sauvegarder résultat
with open("resultat.txt", "w") as f:
    f.write("Moyenne : " + str(moy))

print("Moyenne enregistrée")
