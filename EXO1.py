# Demander le nom
nom = input("Entrez votre nom : ")

# Demander l'âge
age = int(input("Entrez votre âge : "))

# Vérifier majeur ou mineur
if age >= 18:
    print("Vous êtes majeur")
else:
    print("Vous êtes mineur")

# Afficher les nombres pairs de 1 à 100
print("Nombres pairs entre 1 et 100 :")

for i in range(1, 101):
    if i % 2 == 0:
        print(i)
