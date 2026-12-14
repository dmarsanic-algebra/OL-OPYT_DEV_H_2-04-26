tekst = """Lorem ipsum dolor sit amet.
Lorem ipsum consectetur adipiscing elit.
Sed do eiusmod tempor incididunt.
Lorem ipsum dolor sit amet."""

rijec = input("Unesite riječ: ").lower()
tekst = tekst.lower()

brojac = 0

for i in range(len(tekst) - len(rijec) + 1):
    if tekst[i : i + len(rijec)] == rijec:
        brojac += 1

print("Broj pojavljivanja:", brojac)


brojac = 0

for element in tekst.split():
    if element == rijec:
        brojac += 1
print("Riječ se pojavljuje", brojac, "puta.")
