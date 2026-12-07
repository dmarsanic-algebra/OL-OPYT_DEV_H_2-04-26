tekst = "Python"
print(len(tekst))  # 6
print(tekst.upper())  # PYTHON
help(str.upper)


ime = "Petar"
velika_slova = ime.upper()
print(velika_slova)  # PETAR
print("ZAGREB".lower())
print("ZAGREB".capitalize())
print("PYTHON 123!%?".lower())

tekst = "pETAR pERIĆ"
print(tekst.title())  # Petar Perić
print(tekst.capitalize())  # Petar perić

ime = "        PETAR        "
print("|" + ime + "|")
print("|" + ime.strip() + "|")
recenica = "        Python je super!        "
print("|" + recenica + "|")
print("|" + recenica.strip() + "|")
print("|" + recenica.lstrip() + "|")
print("|" + recenica.rstrip() + "|")

print(ime.strip().lower())  # petar
print(ime.strip())
print(ime.lower())


puno_ime = "Petar Perić"
dijelovi = puno_ime.split()
print(dijelovi)  # ['Petar', 'Perić']
print(type(dijelovi))  # <class 'list'>
ime = dijelovi[0]
prezime = dijelovi[1]
print(ime)  # Petar
print(prezime)  # Perić
print("jabuka, kruška, banana".split(", "))  # ['jabuka', 'kruška', 'banana']


datum = "12.07.2026"
dijelovi = datum.split(".")
print(dijelovi)  # ['12', '07', '2026']
dan = dijelovi[0]
mjesec = dijelovi[1]
godina = dijelovi[2]
print("Dan:", dan)  # Dan: 12
print("Mjesec:", mjesec)  # Mjesec: 07
print("Godina:", godina)  # Godina: 2026
print("Prvo slovo dana:", dan[0])  # Prvo slovo dana: 1
print("Prvo slovo dana:", dan[1])  # Prvo slovo dana: 2


rijeci = ["Python", "je", "super", "programski", "jezik"]
poruka = " ".join(rijeci)
print(poruka)
