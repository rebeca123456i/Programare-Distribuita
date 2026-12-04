# Exercitiul 2 - MultiplesFinder

print(" \tCăutător de multipli")
print("Îți arăt multiplii lui x care sunt mai mici decât y.")

while True:
    try:
        x = int(input("\nIntrodu x (număr întreg pozitiv): "))
        y = int(input("Introdu y (număr întreg pozitiv): "))
    except ValueError:
        print(" Scrie doar numere întregi, de exemplu 3.")
        continue

    if x <= 0 or y <= 0:
        print(" Numerele trebuie să fie mai mari decât 0.")
        continue

    multipli = list(range(x, y, x))

    if len(multipli) == 0:
        print(f"Nu există multipli ai lui {x} mai mici decât {y}.")
    else:
        print(f" Multiplii lui {x} mai mici decât {y}:")
        for m in multipli:
            print(m)

    raspuns = input("\nMai încerci? (da/nu): ").strip().lower()
    if raspuns != "da":
        print("La revedere! ")
        break