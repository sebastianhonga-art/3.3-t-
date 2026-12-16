print("*** Arvu numbrid ***") # puudus " 
print()

while True:
    try:
        arv = abs(int(input("Sisesta täisarv => "))) #puudus sulg 
        break
    except ValueError: #puudus koolon
        print("See ei ole täisarv")

if arv == 0: # peab olema ==
    print("Nulliga pole mõtet midagi teha") 
else:
    kogus = 0
    summa = 0 #peab olema ainult =
    suurim = 0
    b = arv
    while b > 0:
        number = b % 10
        summa += number #peab olema +=
        kogus += 1
        if number > suurim:
            suurim = number
        b = b // 10 # rida peab vahetama
    print("Arvus on", kogus, "numbrit") # kogus muutus
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)

