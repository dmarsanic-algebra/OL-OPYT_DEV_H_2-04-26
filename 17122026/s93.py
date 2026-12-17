osoba = ["Ivan", "Ivić", 30]

print(osoba[0])
print(osoba[2])


osoba = {"ime": "Ivan", "prezime": "Ivić", "godine": 30}

print(osoba["ime"])
print(osoba.get("godine"))
print(osoba.get("email", "Nema emaila"))

osoba["email"] = "ivan@example.com"

print(osoba)


osoba.update({"godine": 32, "grad": "Zagreb", "zaposlen": True})

print(osoba)

del osoba["godine"]

print(osoba)

email = osoba.pop("email")

print(email)
print(osoba)


for kljuc in osoba:
    print(kljuc)


for kljuc in osoba.keys():
    print(kljuc)


for vrijednost in osoba.values():
    print(vrijednost)

for kljuc, vrijednost in osoba.items():
    print(f"{kljuc}: {vrijednost}")


print(list(osoba.items()))


zaposlenici = {
    1: {"ime": "Ivan", "godine": 30},
    2: {"ime": "Ana", "godine": 25},
    3: {"ime": "Marko", "godine": 35},
}
