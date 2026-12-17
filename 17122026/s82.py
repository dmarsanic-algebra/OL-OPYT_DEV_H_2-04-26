while True:
    print("\n--- KONVERTER JEDINICA ---")
    print("1. km -> milje")
    print("2. milje -> km")
    print("3. C -> F")
    print("4. F -> C")
    print("5. kg -> lb")
    print("6. lb -> kg")
    print("7. l -> US galon")
    print("8. US galon -> l")
    print("9. kW -> KS")
    print("10. KS -> kW")
    print("0. -> Izlaz ako ne želite nastaviti")

    izbor = input("Odaberite konverziju: ")
    if izbor == "0":
        break

    x = float(input("Unesite vrijednost: "))

    if izbor == "1":
        rezultat = x * 0.6214
        jedinica = "milja"

    elif izbor == "2":
        rezultat = x / 0.6214
        jedinica = "km"

    elif izbor == "3":
        rezultat = x * 9 / 5 + 32
        jedinica = "°F"

    elif izbor == "4":
        rezultat = (x - 32) * 5 / 9
        jedinica = "°C"

    elif izbor == "5":
        rezultat = x * 2.2046
        jedinica = "lb"

    elif izbor == "6":
        rezultat = x / 2.2046
        jedinica = "kg"

    elif izbor == "7":
        rezultat = x * 0.2642
        jedinica = "US gal"

    elif izbor == "8":
        rezultat = x / 0.2642
        jedinica = "L"

    elif izbor == "9":
        rezultat = x * 1.3596
        jedinica = "KS"

    elif izbor == "10":
        rezultat = x / 1.3596
        jedinica = "kW"

    print(f"Rezultat: {rezultat:.2f} {jedinica}")

print("Kraj programa")
