print("*** Arvu uurimine ***")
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
    b = arv
    summa = 0
    suurim = 0

    while b > 0:
        number = b % 10
        summa += number

        if number > suurim:
            suurim = number

        b = b // 10

    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)
    print()

    tagurpidi = 0
    b = arv

    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10

    print("Tagurpidi arv:", tagurpidi)

    if tagurpidi == arv:
        print("Arv on palindroom")
    else:
        print("Arv ei ole palindroom")
