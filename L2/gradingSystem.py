# Exercitiul 1 - GradingSystem (varianta creativa)

print("\t CATALOGUL MAGIC ")
nume = input("Cum te cheamă? ").strip().title()
if nume == "":
    nume = "Student"

print(f"Salut, {nume}! Introdu scoruri între 0 și 100.")
note = []

while True:
    text = input("\nScor (sau 'stop'): ").strip().lower()

    if text == "stop":
        break

    try:
        scor = float(text.replace("%", "").replace(",", "."))
    except ValueError:
        print(" Acesta nu pare un număr. Încearcă 85.")
        continue

    if not 0 <= scor <= 100:
        print("Scorul trebuie să fie între 0 și 100.")
        continue

    if scor >= 90:
        nota, mesaj = "A", " Excelent!"
    elif scor >= 80:
        nota, mesaj = "B", " Foarte bine!"
    elif scor >= 70:
        nota, mesaj = "C", " Bine!"
    elif scor >= 60:
        nota, mesaj = "D", " Se poate mai mult!"
    else:
        nota, mesaj = "F", " Nu renunța, mai încearcă!"

    stele = "*" * int(scor // 20)
    print(f"Nota {nota} - {mesaj} {stele}")
    note.append(f"{scor:g}% -> {nota}")

print(f"\n Catalogul lui {nume}:")
for linie in note:
    print(linie)

print("La revedere! ")