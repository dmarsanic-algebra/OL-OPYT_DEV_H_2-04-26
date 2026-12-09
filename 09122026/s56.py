broj = 13
binarni_broj = bin(broj)
print(binarni_broj)
# 1101 -> 1 * 2^0 + 0 * 2^1 + 1 * 2^2 + 1 * 2^3 = 1 + 0 + 4 + 8 = 13
print(bin(0))
print(bin(2))
print(bin(10))
print(bin(128))
print(bin(255))

print(50 * "*")
print(oct(7))
print(oct(8))
print(oct(10))
print(oct(64))
print(oct(255))

print(50 * "*")

print(hex(10))
print(hex(11))
print(hex(15))
print(hex(16))
print(hex(255))
print(hex(256))


print(hex(64))
print(hex(34))
print(hex(29))


print(50 * "*")

print(int("101", base=2))
print(int("17", base=8))
print(int("FF", base=16))

print(50 * "*")
broj = 255

binarni = bin(broj)
oktalni = oct(broj)
heksadekadski = hex(broj)

print(type(broj))
print(type(binarni))
print(type(oktalni))
print(type(heksadekadski))
