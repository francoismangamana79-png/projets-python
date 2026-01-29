class Etudiant:

    def __init__(self, nom, matricule, notes):
        self.nom = nom
        self.matricule = matricule
        self.notes = notes

    def moyenne(self):
        return sum(self.notes) / len(self.notes)

    def afficher(self):
        print("Nom :", self.nom)
        print("Matricule :", self.matricule)
        print("Moyenne :", self.moyenne())


# Test
e1 = Etudiant("Ali", "A123", [12, 14, 10])
e1.afficher()
