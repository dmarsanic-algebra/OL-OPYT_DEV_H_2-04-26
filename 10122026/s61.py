naziv = "Monitor"
cijena = 250.0
kolicina = 2
popust = 10
pdv = 25

ukupna_cijena = cijena * kolicina

iznos_popusta = ukupna_cijena * popust / 100
cijena_s_popustom = ukupna_cijena - iznos_popusta

iznos_pdv = cijena_s_popustom * pdv / 100
konacna_cijena = cijena_s_popustom + iznos_pdv

print("Proizvod:", naziv)
print("Cijena proizvoda:", cijena, "EUR")
print("Količina:", kolicina)
print("Ukupna cijena:", ukupna_cijena, "EUR")
print("Iznos popusta:", iznos_popusta, "EUR")
print("Cijena s popustom:", cijena_s_popustom, "EUR")
print("Iznos PDV-a:", iznos_pdv, "EUR")
print("Konačna cijena:", konacna_cijena, "EUR")
