nb = 1
while True:
    inp = int(input("Enter le secret number: "))
    if inp > 37:
        print("Trop grand")
    elif(inp < 37):
        print("Trop petit")
    else:
        print(f"Bravo, trouvé en {nb} essais")
        break
    nb+=1