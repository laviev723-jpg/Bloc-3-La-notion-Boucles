total = 0
for n in range(1,4):

    total = total + n
    print("tour", n, "total", total)
###########
n = 4
while n <= 3:
    print("n à la sortie: ",n)
###############

for n in range(1,10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)
#############
while True:
    n = input("entrer le mot:")
    if n == "samiha":
        break

    
