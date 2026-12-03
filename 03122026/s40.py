## Program za izračunavanje troška goriva za putovanje na posao
potrosnja_na_100_km = 5.3
cijena_goriva = 9.56

udaljenost_do_posla = 20
broj_dana = 30

# Potrosnja goriva po kilometru
potrosnja_po_km = potrosnja_na_100_km / 100

# Cijena jednog kilometra voznje
cijena_po_km = potrosnja_po_km * cijena_goriva

# Udaljenost u oba smjera
dnevna_udaljenost = udaljenost_do_posla * 2

# Ukupna mjesecna udaljenost
mjesecna_udaljenost = dnevna_udaljenost * broj_dana

# Ukupan mjesecni trosak goriva
mjesecni_trosak = mjesecna_udaljenost * cijena_po_km

print("Cijena po kilometru:", cijena_po_km, "kn")
print("Dnevna udaljenost:", dnevna_udaljenost, "km")
print("Mjesecna udaljenost:", mjesecna_udaljenost, "km")
print("Mjesecni trosak:", mjesecni_trosak, "kn")

# 2. Zadatak
glavnica = 10000
kamatna_stopa = 2.5
broj_godina = 15

kamatna_stopa_decimalno = kamatna_stopa / 100

kamata = glavnica * kamatna_stopa_decimalno * broj_godina

ukupni_iznos = glavnica + kamata

print("Pocetni iznos:", glavnica, "kn")
print("Kamatna stopa:", kamatna_stopa, "%")
print("Broj godina:", broj_godina)
print("Ostvarena kamata:", kamata, "kn")
print("Ukupni iznos:", ukupni_iznos, "kn")
print("Prosjecna mjesecna kamata:", kamata / (broj_godina * 12), "kn")
