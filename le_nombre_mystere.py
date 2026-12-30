N = 0
essais = 0
while N != 37:
    N = int(input("Ton nombre : "))
    essais = essais+1
    if N < 37:
        print("trop petit ")
    elif N > 37:
        print("trop grand")

    else:
        print("Bravo, trouvé en ", essais ,"essais")        
    
