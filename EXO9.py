import csv

try:
    with open("employes.csv", "r", encoding="utf-8") as f:
        lecteur = csv.reader(f)

        # Sauter l'en-tête
        header = next(lecteur)

        total = 0
        nb = 0

        for ligne in lecteur:

            # Vérifier que la ligne contient au moins 3 colonnes
            if len(ligne) >= 3:

                salaire = float(ligne[2])
                total += salaire
                nb += 1

    if nb > 0:
        print("Salaire moyen :", total / nb)
    else:
        print("Aucune donnée trouvée")

except FileNotFoundError:
    print("Erreur : fichier employes.csv introuvable")

except ValueError:
    print("Erreur : salaire invalide dans le fichier")

except Exception as e:
    print("Erreur :", e)
