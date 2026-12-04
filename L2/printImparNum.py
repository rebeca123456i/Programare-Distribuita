# Exercitiul suplimentar - numere impare pana la n

print("\tNumere impare")
print("Îți arăt toate numerele impare până la n.")

while True:
    text = input("\nIntrodu n (sau 'stop'): ").strip().lower()

    if text == "stop":
        print("La revedere! ")
        break

    try:
        n = int(text)
    except ValueError:
        print("Scrie un număr întreg, de exemplu 10.")
        continue

    if n < 1:
        print(" Numărul trebuie să fie cel puțin 1.")
        continue

    impare = []


    for i in range(1, n + 1, 2):
        impare.append(str(i))

    print(" Rezultat:", ", ".join(impare))