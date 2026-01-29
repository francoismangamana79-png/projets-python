class Etudiant:

    def __init__(self, nom, moyenne):
        self.nom = nom
        self.moyenne = moyenne


etudiants = []

while True:

    nom = input("Nom (stop pour quitter) : ")

    if nom == "stop":
        break

    moy = float(input("Moyenne : "))

    e = Etudiant(nom, moy)
    etudiants.append(e)


print("Liste des étudiants :")

for e in etudiants:
    print(e.nom, "-", e.moyenne)
