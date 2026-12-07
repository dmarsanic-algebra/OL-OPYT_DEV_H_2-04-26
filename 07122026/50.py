ime = "Petar"
prezime = "Perić"
godine = 30
puno_ime = f"Puno ime i prezime je: {ime} {prezime}"
print(puno_ime)
print(f"Zovem se {ime} i imam {godine} godina.")


poruka = "Ime: " + ime + ", godine: " + str(godine)
poruka = "Ime: {}, godine: {}".format(ime, godine)
poruka = f"Ime: {ime}, godine: {godine}"
print(poruka)


a = 10
b = 5
print(f"{a} + {b} = {a + b}")  # 10 + 5 = 15
print(f"{a} - {b} = {a - b}")  # 10 - 5 = 5
print(f"{a} * {b} = {a * b}")  # 10 * 5 = 50
print(f"{a} / {b} = {a / b}")  # 10 / 5 = 2.0


tekst = "Python"
print(f"Tekst ima {len(tekst)} znakova.")
print(f"Prvi znak je {tekst[0]}.")
print(f"Posljednji znak je {tekst[-1]}.")


broj = 12.3456789
print(f"Broj: {broj:.2f}")  # Broj: 12.35
print(f"Broj: {broj:.1f}")
print(f"Broj: {broj:.3f}")

popust = 0.15
print(f"Popust: {popust:.0%}")  # Popust:
print(f"Popust: {popust:.2%}")  # Popust:
broj_racuna = 42
print(f"Broj računa: {broj_racuna:015d}")  # Broj računa: 00042

tekst = "Python"
print(f"|{tekst:>10}|")  # Tekst:     Python
print(f"|{tekst:<10}|")  # Tekst: Python
print(f"|{tekst:^10}|")  # Tekst:   Python


proizvod1 = "Monitor"
proizvod2 = "Tipkovnica"
cijena1 = 250
cijena2 = 79.99
print(f"{'Proizvod':<15}{'Cijena':>10}")
print("-" * 25)
print(f"{proizvod1:<15}{cijena1:>10.2f}")
print(f"{proizvod2:<15}{cijena2:>10.2f}")
