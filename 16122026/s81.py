rijec = input("Unesite riječ: ").lower()
obrnuta_rijec = ""
i = len(rijec) - 1

while i >= 0:
    obrnuta_rijec = obrnuta_rijec + rijec[i]
    i -= 1

if rijec == obrnuta_rijec:
    print("Riječ je palindrom.")
else:
    print("Riječ nije palindrom.")

broj = int(input("Upiši broj: "))

for i in range(1, 11):
    print(f"{broj} x {i} = {broj * i}")
