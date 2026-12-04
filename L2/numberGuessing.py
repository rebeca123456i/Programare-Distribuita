# Exercitiul 3 - NumberGuessing

import random

print("\tGhicește numărul ")
print("M-am gândit la un număr între 1 și 20. Ai 5 încercări.")

while True:
    secret = random.randint(1, 20)
    incercari = 0
    ghicit = False

    while incercari < 5:
        text = input(f"\nÎncercarea {incercari + 1} din 5: ")

        try:
            numar = int(text)
        except ValueError:
            print(" Scrie un număr întreg. Nu ai pierdut încercarea.")
            continue

        if numar < 1 or numar > 20:
            print(" Numărul trebuie să fie între 1 și 20.")
            continue

        incercari += 1

        if numar == secret:
            print(f" Corect! Ai ghicit din {incercari} încercări.")
            ghicit = True
            break
        elif numar > secret:
            print(" Prea mare")
        else:
            print(" Prea mic")

    if not ghicit:
        print(f"\n Ai rămas fără încercări. Numărul era {secret}.")

    raspuns = input("\nMai joci? (da/nu): ").strip().lower()
    if raspuns != "da":
        print("La revedere! ")
        break