etudiants = [
    {"nom": "Ali", "age": 20, "moyenne": 12},
    {"nom": "Paul", "age": 19, "moyenne": 8},
    {"nom": "Sara", "age": 22, "moyenne": 15}
]

# Afficher les admis
print("Étudiants admis :")

for e in etudiants:
    if e["moyenne"] >= 10:
        print(e["nom"])

# Moyenne générale
total = 0

for e in etudiants:
    total += e["moyenne"]

moyenne_classe = total / len(etudiants)
print("Moyenne classe :", moyenne_classe)
