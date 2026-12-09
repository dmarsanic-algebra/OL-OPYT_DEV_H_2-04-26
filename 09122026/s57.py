oktet1 = 192
oktet2 = 168
oktet3 = 0
oktet4 = 184

print("Dekadski:")
print(oktet1, oktet2, oktet3, oktet4, sep=".")

print("Binarni:")
print(bin(oktet1), bin(oktet2), bin(oktet3), bin(oktet4), sep=".")

print("Oktalni:")
print(oct(oktet1), oct(oktet2), oct(oktet3), oct(oktet4), sep=".")

print("Heksadekadski:")
print(hex(oktet1), hex(oktet2), hex(oktet3), hex(oktet4), sep=".")


print(50 * "*")
red_hex = "EA"
green_hex = "43"
blue_hex = "35"

red = int(red_hex, 16)
green = int(green_hex, 16)
blue = int(blue_hex, 16)

print(red, green, blue, sep="-")

print(50 * "*")

red_hex = hex(red)
green_hex = hex(green)
blue_hex = hex(blue)

print(red_hex, green_hex, blue_hex, sep="")
