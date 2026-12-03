print("Convertor de temperaturi")
print("1) Celsius -> Fahrenheit")
print("2) Fahrenheit -> Celsius")

optiune = input("Alege 1 sau 2: ")

try:
    if optiune == "1":
        celsius = float(input("Temperatura în °C: "))
        fahrenheit = celsius * 9 / 5 + 32
        print(f"{celsius} °C = {fahrenheit:.1f} °F")

    elif optiune == "2":
        fahrenheit = float(input("Temperatura în °F: "))
        celsius = (fahrenheit - 32) * 5 / 9
        print(f"{fahrenheit} °F = {celsius:.1f} °C")

    else:
        print("Opțiune invalidă, alege 1 sau 2.")
except ValueError:
    print("Scrie un număr!")