ime = "Petar"
prezime = "Perić"
godine = 30
visina = 180.5
zaposlen = True
poruka = "Ime: {}, godine: {}, visina: {}, zaposlen: {}".format(
    ime, godine, visina, zaposlen
)
print(poruka)
print("{} {}".format(ime, prezime))
print("{} {}".format(prezime, ime))
print("{0} {1}".format(ime, prezime))
print("{1} {0}".format(ime, prezime))
print("{0} {0} {1}".format(ime, prezime))
print("Ime: {ime}, godine: {godine}".format(ime=ime, godine=godine))
