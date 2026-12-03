#Acest exercitiu este destinat pentru a determina daca un numar este par sau impar
print("\t Numarul este par sau impar")

numere=[]
while True:
    text = input("\nNumăr întreg (sau 'stop'): ")
    if text == "stop":
        print("La revedere")
        break
    try:
        n = int(text)
        numere.append(n)
        if n% 2 ==0:
            print(f" {n} este par.")
        else:
            print(f"{n} este impar.")
    except ValueError:
        print("Nu e un număr întreg, încearcă din nou.")
print("\tLista numerelor introduse")

if len(numere)==0:
    print("Nu ai introdus niciun numar")
else:
    for n in numere:
        if n% 2 ==0:
            print(f"{n} - par")
        else:
            print(f"{n} - impar")

