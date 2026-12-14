for broj in range(1, 31):
    if broj % 3 == 0 and broj % 6 == 0 and broj % 9 == 0:
        print(broj)

for broj in range(1, 31):
    if broj % 3 == 0 or broj % 6 == 0 or broj % 9 == 0:
        print(broj)


for broj in range(1, 31):
    if broj % 3 == 0:
        print(broj, "je djeljiv s 3")

    if broj % 6 == 0:
        print(broj, "je djeljiv sa 6")

    if broj % 9 == 0:
        print(broj, "je djeljiv s 9")


rijec = input("Unesite riječ: ").lower()

obrnuta_rijec = ""
# Kapak != kapaK
# 1. k + "" = k
# 2. a + k = ak
# 3. p + ak = pak
# 4. a + pak = apak
# 5. k + apak = kapak
for slovo in rijec:
    obrnuta_rijec = slovo + obrnuta_rijec

if rijec == obrnuta_rijec:
    print("Riječ je palindrom.")
else:
    print("Riječ nije palindrom.")
