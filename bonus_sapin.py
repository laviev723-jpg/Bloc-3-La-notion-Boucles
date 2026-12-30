hauteur = int(input("donner la hauteur : "))
for n in range (1,hauteur+1):
    espace = " " * (hauteur-n)
    etoile = "*" * (2 * n-1)
    print(espace + etoile)

