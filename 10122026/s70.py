recenica = "Python"

for slovo in recenica:
    print(slovo, end="")
print()

tekst = input("Unesite tekst: ")

brojac = 0

for znak in tekst:
    # brojac = brojac + 1
    brojac += 1

print("Broj znakova:", brojac)
