def tri_bulles(liste):

    n = len(liste)

    for i in range(n):
        for j in range(0, n-i-1):

            if liste[j] > liste[j+1]:
                liste[j], liste[j+1] = liste[j+1], liste[j]

    return liste


tab = [5, 3, 8, 2]
print(tri_bulles(tab))
