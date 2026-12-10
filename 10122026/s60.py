broj1 = 10
broj2 = 20
broj3 = 30

prosjek = (broj1 + broj2 + broj3) / 3

print(prosjek)

print("*" * 50)

broj1 = float(input("Unesite prvi broj: "))
broj2 = float(input("Unesite drugi broj: "))

rezultat = broj1 / broj2

print(rezultat)


cijena = 200
pdv = 25 / 100

iznos_pdv = cijena * pdv
ukupna_cijena = cijena + iznos_pdv

print("PDV:", iznos_pdv)
print("Ukupna cijena:", ukupna_cijena)


a = 10
b = 20

"""
temp = a
a = b
b = temp
"""
a, b = b, a

print("a:", a)
print("b:", b)
