
# =====================================
# TERVITAMINE
# =====================================

def tervita(nimi):
    print("Tere, " + nimi + "!")

tervita("Kasutaja")

nimi1 = input("Sisesta oma nimi: ")
tervita(nimi1)


# =====================================
# KAHE ARVU SUMMA
# =====================================

def summa(arv1: float, arv2: float) -> float:
    return arv1 + arv2


print("\n--- summa() funktsiooni kasutamine ---")

esimene_arv = float(input("Sisesta esimene arv: "))
teine_arv = float(input("Sisesta teine arv: "))

summa_tulemus = summa(esimene_arv, teine_arv)
print(f"Kahe arvu summa on: {summa_tulemus}")

summa_tulemus = summa(5, 10)
print(f"Kahe arvu summa on: {summa_tulemus}")


# =====================================
# SUMMA JA KORRUTIS
# =====================================

def summa_ja_korrutis(arv1: float, arv2: float) -> tuple:
    summa_tulemus = arv1 + arv2
    korrutise_tulemus = arv1 * arv2

    return summa_tulemus, korrutise_tulemus


print("\n--- summa_ja_korrutis() funktsiooni kasutamine ---")

esimene_arv = float(input("Sisesta esimene arv: "))
teine_arv = float(input("Sisesta teine arv: "))

summa_vastus, korrutise_vastus = summa_ja_korrutis(
    esimene_arv, teine_arv
)

print(f"Kahe arvu summa on: {summa_vastus}")
print(f"Kahe arvu korrutis on: {korrutise_vastus}")


# =====================================
# KÄIBEMAKSU ARVUTAMINE
# =====================================

KÄIBEMAKS = 0.24


def arvuta_käibemaks() -> float:
    hind = float(input("Sisesta hind: "))
    hind_käibemaksuga = hind * (1 + KÄIBEMAKS)

    return hind_käibemaksuga


print("\n--- arvuta_käibemaks() kasutamine ---")

hind_käibemaksuga = arvuta_käibemaks()

print(f"Hind käibemaksuga on: {hind_käibemaksuga:.2f}")


# =====================================
# LAMBDA FUNKTSIOON
# =====================================

arvuta_käibemaks_lambda = lambda hind: hind * (1 + KÄIBEMAKS)

print("\n--- Lambda käibemaksu arvutamine ---")

hind = float(input("Sisesta hind: "))

lambda_tulemus = arvuta_käibemaks_lambda(hind)

print(f"Hind käibemaksuga (lambda) on: {lambda_tulemus:.2f}")


# =====================================
# FAKTORIAAL
# =====================================

def faktorial(n: int) -> int:

    if n < 0:
        raise ValueError("Faktoriaal on defineeritud ainult mittenegatiivsete arvude jaoks.")

    faktoriaali_tulemus = 1

    for i in range(2, n + 1):
        faktoriaali_tulemus *= i

    return faktoriaali_tulemus


print("\n--- faktorial() kasutamine ---")

arv = int(input("Sisesta arv faktoriaali arvutamiseks: "))

faktoriaali_vastus = faktorial(arv)

print(f"Arvu {arv} faktoriaal on: {faktoriaali_vastus}")


# =====================================
# FAKTORIAAL REKURSIOONIGA
# =====================================

def faktorial_rekursioon(n: int) -> int:

    if n < 0:
        raise ValueError("Faktoriaal on defineeritud ainult mittenegatiivsete arvude jaoks.")

    if n == 0:
        return 1

    return n * faktorial_rekursioon(n - 1)


print("\n--- faktorial_rekursioon() kasutamine ---")

arv = int(input("Sisesta arv rekursiivse faktoriaali arvutamiseks: "))

rekursiooni_vastus = faktorial_rekursioon(arv)

print(f"Arvu {arv} faktoriaal rekursiooniga on: {rekursiooni_vastus}")


# =====================================
# LAMBDA KASUTAMINE JÄRJESTAMISEL
# =====================================

print("\n--- Lambda kasutamine järjestamisel ---")

opilased = [
    ("Mari", 17),
    ("Juku", 15),
    ("Anu", 16)
]

print("Õpilased vanuse järgi:")
print(sorted(opilased, key=lambda opilane: opilane[1]))

print("Kõige vanem õpilane:")
print(max(opilased, key=lambda opilane: opilane[1]))

