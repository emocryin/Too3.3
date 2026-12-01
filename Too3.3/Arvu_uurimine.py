# *** Arvu uurimine ***

# Sisesta täisarv => kaks
# See ei ole täisarv
# Sisesta täisarv => 3784
# Numbrite summa: 22
# Suurim number: 8

# Tagurpidi arv: 4873
# Arv ei ole palindroom

# *** Arvu uurimine ***

# Sisesta täisarv => -12321
# Numbrite summa: 9
# Suurim number: 3

# Tagurpidi arv: 12321
# Arv on palindroom

print("*** Arvu uurimine ***")
print()
while True:  # lisatud koolon
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  # lisatud puuduv sulg
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:  # eemaldatud jutumärgid nulli ümber
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0  # "==" muudetud "=" peale
    while b > 0:
        number = b % 10  # "/" muudetud "%" peale
        summa += number  # "=+" muudetud "+=" peale
        if number > suurim:  # "<" muudetud ">" peale
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa)  # lisatud koma muutuja ette
    print("Suurim number:", suurim)
    print()
    tagurpidi = 0
    b = arv  # tagastati muutujale b algne väärtus
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:  # "=" muudetud "==" peale
        print("Arv on palindroom")  # korrigeeritud jutumärgid
    else:  # lisatud koolon
        print("Arv ei ole palindroom")

