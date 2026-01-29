phrase = input("Entrez une phrase : ")

mots = phrase.split()

# Nombre de mots
print("Nombre de mots :", len(mots))

# Mot le plus long
plus_long = max(mots, key=len)
print("Mot le plus long :", plus_long)

# Palindrome
phrase2 = phrase.replace(" ", "").lower()

if phrase2 == phrase2[::-1]:
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")
