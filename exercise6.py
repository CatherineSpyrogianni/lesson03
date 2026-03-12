x = int(input("Give x: "))
y = int(input("Give y: "))
z = int(input("Give z: "))

maximum = x

if y > maximum:
    maximum = y

if z > maximum:
    maximum = z

print(maximum)