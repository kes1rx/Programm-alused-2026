# Matemaatika teadmiste kontrollimine

import random

print("*** Matemaatika teadmiste kontrollimine ***")
print()

# Küsin kasutajalt raskusastet

while True:
    try:
        tase = int(input("Vali tase (1, 2 või 3) => "))

        if tase >= 1 and tase <= 3:
            break
        else:
            print("Vali tase 1, 2 või 3")

    except ValueError:
        print("See ei ole arv")

# Määran arvude suuruse vastavalt tasemele

if tase == 1:
    max_arv = 10
elif tase == 2:
    max_arv = 50
else:
    max_arv = 100

# Küsin näidete arvu

kogus = int(input("Mitu näidet soovid lahendada? "))

oiged = 0

tehted = ["+", "-", "*", "/", "**"]

# Alustan ülesannete lahendamist

for i in range(1, kogus + 1):

    while True:
        arv1 = random.randint(1, max_arv)
        arv2 = random.randint(1, max_arv)

        tehe = random.choice(tehted)

        if tehe == "**":
            arv1 = random.randint(1, 5)
            arv2 = random.randint(1, 3)

        if tehe == "+":
            tulemus = arv1 + arv2
        elif tehe == "-":
            tulemus = arv1 - arv2
        elif tehe == "*":
            tulemus = arv1 * arv2
        elif tehe == "/":
            tulemus = arv1 / arv2
        else:
            tulemus = arv1 ** arv2

        print()
        print(i, ". näide: ", arv1, tehe, arv2, " = ", sep="", end="")

        try:
            vastus = float(input())
        except ValueError:
            print("Palun sisesta arvuline väärtus!")
            continue

        if vastus == tulemus:
            print("Õige!")
            oiged += 1
        else:
            print("Vale. Õige vastus on", tulemus)

        break

# Arvutan tulemuse

protsent = oiged / kogus * 100

print()
print("*** Kokkuvõte ***")
print("Õigeid vastuseid:", oiged, "/", kogus)
print("Tulemus:", protsent, "%")

# Määran hinde

if protsent >= 90:
    hinne = 5
elif protsent >= 75:
    hinne = 4
elif protsent >= 50:
    hinne = 3
elif protsent >= 25:
    hinne = 2
else:
    hinne = 1

print("Hinne:", hinne)