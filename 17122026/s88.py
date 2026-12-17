vozila = ["BMW", "Audi", "Ford"]

vozila.append("Toyota")

print(vozila)

vozila.insert(1, "Mercedes")

print(vozila)


brojevi = [5, 2, 8, 2, 1]

print(len(brojevi))  # 5
print(brojevi.count(11))  # 2


brojevi = [5, 2, 8, 2, 1]

sortirani = sorted(brojevi)

print(brojevi)
print(sortirani)


brojevi.sort()

print(brojevi)


brojevi = [10, 30, 20]
for broj in reversed(brojevi):
    print(broj, end=" ")

brojevi.reverse()

print(brojevi)
