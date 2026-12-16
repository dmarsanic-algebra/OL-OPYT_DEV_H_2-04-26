broj = 0

while broj < 10:
    print(broj)
    broj += 3

    if broj == 5:
        break


print("Kraj petlje")


while True:
    naredba = "izlaz"  # input("Unesite naredbu: ")
    print(f"Unijeli ste: {naredba}")

    if naredba == "izlaz":
        break


print("Doviđenja!")


broj = 0

while broj < 10:
    broj += 1

    if broj % 2 == 0:
        continue

    print(broj)


broj = 5

if broj > 0:
    pass

print("Program se nastavlja")


i = 0

while i < 5:
    i += 1

    if i == 2:
        continue

    if i == 4:
        break

    print(i)
