bodovi = 100

if bodovi >= 90:
    print("Odličan (5)")
elif bodovi >= 80:
    print("Vrlo dobar (4)")
elif bodovi >= 65:
    print("Dobar (3)")
elif bodovi >= 50:
    print("Dovoljan (2)")
else:
    print("Nedovoljan (1)")

print("Kraj")


broj = 15

if broj > 5:
    print("A")
if broj > 10:
    print("B")


if broj > 5:
    print("A")
elif broj > 10:
    print("B")


godine = int(input("Unesite godine: "))

if godine < 0:
    print("Neispravan unos.")
elif godine <= 6:
    print("Ulaz je besplatan.")
elif godine <= 17:
    print("Cijena ulaznice: 5 EUR")
elif godine <= 64:
    print("Cijena ulaznice: 10 EUR")
else:
    print("Cijena ulaznice: 6 EUR")
