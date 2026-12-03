# 1. Ostunimekiri
# Loo list ['piim', 'leib', 'või']. Lisa lõppu juust, algusesse munad, eemalda või. Sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.
tooted=['piim', 'leib', 'või']
print("Tooted enne muutmist:", tooted)
tooted.append('juust')
print("Tooted pärast juustu lisamist:", tooted)
tooted.insert(0, 'munad')
print("Tooted pärast munade lisamist:", tooted)
tooted.remove('või')
print("Tooted pärast või eemaldamist:", tooted)
tooted.sort()
print("Tooted pärast sorteerimist:", tooted)
for i, toode in enumerate(tooted, 1): #1 tähendab, et loendamine algab 1-st
    print(f"{i}. {toode}")
    print("Tooted kokku: ", len(tooted))
# 1. Ostunimekiri
# Küsi iga toote kohta eraldi, kas kasutaja soovib seda osta:
# piim, sai, leib ja vähemalt kaks toodet veel.
# Hinnad loo juhuslikult: round(random.uniform(0.5, 3), 2).
# Kui kasutaja ostab, küsi kogus ja kontrolli isdigit()-ga.
# Lõpus kuva tðekk: toode, kogus, hind, summa ja kõige all kogusumma.
# Listide kasutades
from random import *
hinnad=[] #tühi hindade jaoks
for toode in tooted:
    hind = round(uniform(0.5, 3), 2)
    hinnad.append(hind)
print("Tooted ja hinnad:")
for i in range(len(tooted)):
    print(f"{tooted[i]} {hinnad[i]} €")

for ost in tooted:
    while True:
        vastus = input(f"Kas soovid osta {ost}? (jah/ei): ").strip().lower()

        if vastus in ['jah', 'ei']:
            break
        else:
            print("Palun sisesta 'jah' või 'ei'.")

    if vastus == 'jah':
        while True:
            kogus = input(f"Kui palju {ost} soovid osta? ")

            if kogus.isdigit() and int(kogus) > 0:
                kogus = int(kogus)
                break
            else:
                print("Palun sisesta positiivne täisarv.")

        summa = kogus * hinnad[tooted.index(ost)]
        print(f"Ostetud: {kogus} x {ost} = {summa:.2f} €")

        for i in range(len(tooted)):
            print(f"{tooted[i]}: {hinnad[i]} €")

arve = []  # tühi list arve jaoks

for ost in tooted:
    while True:
        vastus = input(f"Kas soovid osta {ost}? (jah/ei): ").strip().lower()

        if vastus in ['jah', 'ei']:
            break
        else:
            print("Palun sisesta 'jah' või 'ei'.")

    if vastus == 'jah':
        while True:
            kogus = input(f"Kui palju {ost} soovid osta? ")

            if kogus.isdigit() and int(kogus) > 0:
                kogus = int(kogus)
                break
            else:
                print("Palun sisesta positiivne täisarv.")

        summa = kogus * hinnad[tooted.index(ost)]
        print(f"Ostetud: {kogus} x {ost} = {summa:.2f} €")

        arve.append((ost, kogus, hinnad[tooted.index(ost)], summa))

print("Tðekk:")

for toode, kogus, hind, summa in arve:
    print(f"{toode}: {kogus} x {hind} € = {summa:.2f} €")

kogu_summa = sum(summa for _, _, _, summa in arve)

print(f"Kokku: {kogu_summa:.2f} €")

# 2. Hinded
# Antud on hinnete list. Väljasta hinnete arv, keskmine (kaks komakohta),
# parim ja halvim hinne ning mitu viit on.

hinnete_list = []

for i in range(1, 6):
    while True:
        hinne = input(f"Sisesta {i}. hinne (1-5): ")

        if hinne.isdigit() and 1 <= int(hinne) <= 5:
            hinnete_list.append(int(hinne))
            break
        else:
            print("Palun sisesta hinne vahemikus 1 kuni 5.")

print("Hinnete arv:", len(hinnete_list))
print(f"Keskmine hinne: {sum(hinnete_list) / len(hinnete_list):.2f}")
print("Parim hinne:", max(hinnete_list))
print("Halvim hinne:", min(hinnete_list))
print("Viite arv:", hinnete_list.count(5))