x = int(input("Give x: "))
y = int(input("Give y: "))
z = int(input("Give z: "))
if x >= y and x >= z:
    print(x)
elif y >= x and y >= z:
    print (y)
else:
    print (z)