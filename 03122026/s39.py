# 1.

ime = "Petar"
prezime = "Peric"
godina_rodenja = 1995
drzava_rodenja = "Hrvatska"
zaposlen = True
tezina = 86.7
spol = "M"

print("Ime:", ime)
print("Prezime:", prezime)
print("Godina rodenja:", godina_rodenja)
print("Drzava rodenja:", drzava_rodenja)
print("Zaposlen:", zaposlen)
print("Tezina:", tezina, "kg")
print("Spol:", spol)

# 2.
a = 10
b = 5

povrsina = a * b

print("Stranica a:", a, "cm")
print("Stranica b:", b, "cm")
print("Povrsina:", povrsina, "cm2")

# 3.
snaga_kw = 1.3
sati_dnevno = 2
broj_dana = 30
cijena_kwh = 0.15

dnevna_potrosnja = snaga_kw * sati_dnevno

mjesecna_potrosnja = dnevna_potrosnja * broj_dana

mjesecni_trosak = mjesecna_potrosnja * cijena_kwh

print("Dnevna potrosnja:", dnevna_potrosnja, "kWh")

print("Mjesecna potrosnja:", mjesecna_potrosnja, "kWh")

print("Mjesecni trosak:", mjesecni_trosak, "EUR")

# 4.
a = 4
b = 3
c = 5

visina_a = 3

povrsina = (a * visina_a) / 2

opseg = a + b + c

print("Stranica a:", a, "cm")
print("Stranica b:", b, "cm")
print("Stranica c:", c, "cm")
print("Povrsina:", povrsina, "cm2")
print("Opseg:", opseg, "cm")
