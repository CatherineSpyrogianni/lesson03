wres = int(input("Dwse wres: "))
lepta = int(input("Dwse lepta: "))
deyterolepta = int(input("Dwse deyterolepta: "))

if wres < 10:
    message1 = "0" + str(wres)
else:
    message1 = str(wres)

if lepta < 10:
    message2 = "0" + str(lepta)
else:
    message2 = str(lepta)

if deyterolepta<10:
    message3 = "0" + str(deyterolepta)
else:
    message3 = str(deyterolepta)

message = message1 + ":" + message2 + ":" + message3
print(message)