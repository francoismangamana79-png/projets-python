try:
    a = float(input("Entrez un nombre : "))
    b = float(input("Entrez un autre nombre : "))

    resultat = a / b
    print("Résultat :", resultat)

except ZeroDivisionError:
    print("Erreur : division par zéro")

except ValueError:
    print("Erreur : mauvaise saisie")

finally:
    print("Fin du programme")
