print("*** Arvu numbrid ***")
print()

while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")

if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0
    suurim = 0
    b = arv
    while b > 0:
        number = b % 10
        summa += number
        kogus += 1
        if number > suurim:
            suurim = number
        b = b // 10
    print("Arvus on", kogus, "numbrit")
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)

