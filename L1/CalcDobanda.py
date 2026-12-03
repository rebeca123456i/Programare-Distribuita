# exercitiul 3 -calcul dobanda simpla

print("  \tCalculator de dobanda simpla")
try:
    principal = float(input("Intodu suma initiala: "))
    rata = float(input("Intodu rata anuala % :"))
    timp = float(input("Introdu timpul in ani: "))

    if principal <0 or rata <0 or timp <0:
        print("Valorile nu pot fi negative.")
    else:
        dobanda = (principal * rata * timp) / 100
        total = principal + dobanda
        print("   \tRezultat: ")
        print(f"Dobanda este : {dobanda}lei ")
        print(f"Suma totala: {total:.2f} lei ")
except ValueError:
    print("Te rog introdu doar numere intregi")



