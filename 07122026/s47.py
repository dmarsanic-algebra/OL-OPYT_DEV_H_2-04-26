tekst = "Python"
print(tekst[0])  # P
print(tekst[1])  # y
print(tekst[2])  # t
print(tekst[3])  # h
print(tekst[4])  # o
print(tekst[5])  # n
print(tekst[-1])  # n
print(tekst[-2])  # o
print(tekst[-3])  # h

ime = "Petar"
prezime = "Perić"
inicijali = ime[0] + "." + prezime[0] + "."
print(inicijali)  # P.P.


tekst = "Dobar dan"
print(tekst[0])  # D
print(tekst[1])  # o
print(tekst[2])  # b
print(tekst[3])  # a
print(tekst[4])  # r
print(tekst[5])  #
print(tekst[6])  # d
print(tekst[7])  # a
print(tekst[8])  # n

print(50 * "*")
# '1' + '1' + '1' + '1' = 1111
# 4 * '1' = 1111


print(len("Python"))  # 6
print(len("Petar"))  # 5
print(len("Dobar dan"))  # 9
print(len(""))  # 0
tekst = "Python"
print(tekst[len(tekst) - 1])  # n
print(tekst[0:3])  # Pyt
print(tekst[1:4])  # yth
print(tekst[2:5])  # tho
print(tekst[:3])  # Pyt
print(tekst[3:])  # hon
print(tekst[:])  # Python
print(tekst[-3:])  # hon
print(tekst[:-2])  # Pyth
print(tekst[::2])  # Pto
print(tekst[::-1])  # nohtyP


broj_kartice = input("Unesite broj kartice: ")
zadnje_znamenke = broj_kartice[-4:]
skriveni_broj = "**** **** **** " + zadnje_znamenke
print("Broj kartice:", skriveni_broj)
