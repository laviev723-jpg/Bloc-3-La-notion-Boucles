N = int(input("enter N :"))
somme = 0
compteur = 1
if N == 0:
    print(N)
elif N == 100:
    print("5050")
else:
 while compteur <= N:
    somme = somme + compteur
    compteur = compteur + 1
 print("somme",somme)  
 
