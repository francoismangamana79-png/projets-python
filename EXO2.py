# Fonction moyenne
def calcul_moyenne(notes):
    somme = sum(notes)
    moyenne = somme / len(notes)
    return moyenne


# Fonction mention
def mention(moyenne):
    if moyenne < 10:
        return "Ajourné"
    elif moyenne < 12:
        return "Passable"
    elif moyenne < 15:
        return "Bien"
    else:
        return "Très bien"


# Test
notes1 = [12, 14, 10, 9]
moy = calcul_moyenne(notes1)

print("Moyenne :", moy)
print("Mention :", mention(moy))
