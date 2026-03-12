name1 = "Νίκος"
name2 = "Κατερίνα"

x1 = int(input("Δώσε τιμή στο ζάρι χ1: "))
y1 = int(input("Δώσε τιμή στο ζάρι y1: "))
x2 = int(input("Δώσε τιμή στο ζάρι χ2: "))
y2 = int(input("Δώσε τιμή στο ζάρι y2: "))

sum1 = x1+y1
sum2 = x2+y2

if sum1> sum2:
    print("Νίκησε ο Νίκος")
elif sum1 < sum2:
    print("Νίκησε η Κατερίνα")
else:
    print("Ισοπαλία - Ξαναρίξτε τα ζάρια")