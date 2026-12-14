
# Funktsioonid - Töö 5.1
# Kasutaja funktsioonide loomine


# Ülesanne 10. Liigaasta
def is_year_leap(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False


print("Liigaasta:")
print(is_year_leap(2024))
print(is_year_leap(1900))


# Ülesanne 14. Faktoriaal
def factorial(n):
    tulemus = 1
    for i in range(1, n + 1):
        tulemus *= i
    return tulemus


print("\nFaktoriaal:")
print(factorial(5))
print(factorial(0))


# Ülesanne 15. Täishäälikud
def count_vowels(text):
    taishaalikud = "aeiouõäöü"
    kogus = 0

    for taht in text.lower():
        if taht in taishaalikud:
            kogus += 1

    return kogus


print("\nTäishäälikud:")
print(count_vowels("Programmeerimine"))
print(count_vowels("Tere maailm"))


# Ülesanne 18. Hinne punktidest
def grade(points):
    if points < 0 or points > 100:
        return "Vigased punktid"
    elif points >= 90:
        return 5
    elif points >= 75:
        return 4
    elif points >= 50:
        return 3
    else:
        return 2


print("\nHinne punktidest:")
print(grade(82))
print(grade(120))


# Ülesanne 22. Fibonacci jada
def fibonacci(n):
    jada = []

    a = 0
    b = 1

    for i in range(n):
        jada.append(a)
        a, b = b, a + b

    return jada


print("\nFibonacci jada:")
print(fibonacci(9))
print(fibonacci(5))

