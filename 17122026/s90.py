brojevi = [1, 2, 3, 4, 5]

kvadrati = []

for broj in brojevi:
    kvadrati.append(broj**2)

print(kvadrati)


brojevi = [1, 2, 3, 4, 5]

kvadrati = [broj**2 for broj in brojevi]

print(kvadrati)


parni = []

for broj in range(1, 11):
    if broj % 2 == 0:
        parni.append(broj)

print(parni)


parni = [broj for broj in range(1, 11) if broj % 2 == 0]
print(parni)


imena = ["ana", "marko", "ivan"]

kapitalizirana_imena = [ime.upper() for ime in imena]

print(kapitalizirana_imena)
