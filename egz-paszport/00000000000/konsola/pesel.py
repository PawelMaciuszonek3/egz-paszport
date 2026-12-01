WAGI = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]


def sprawdz_plec(pesel):
    if int(pesel[9]) % 2 == 0:
        return "K"
    return "M"


# **********************************************
# nazwa funkcji: sprawdz_sume_kontrolna
# opis funkcji: liczy sume kontrolna PESEL i porownuje ja z 11. cyfra
# parametry: pesel - numer PESEL zapisany jako napis 11 cyfr
# zwracany typ i opis: bool - True gdy suma zgodna, False gdy niezgodna
# autor: 00000000000
# **********************************************
def sprawdz_sume_kontrolna(pesel):
    S = 0
    for i in range(10):
        S += int(pesel[i]) * WAGI[i]
    M = S % 10
    if M == 0:
        R = 0
    else:
        R = 10 - M
    return R == int(pesel[10])


if __name__ == "__main__":
    pesel = "00000000000"
    pesel = input("Podaj numer PESEL: ")
    if sprawdz_plec(pesel) == "K":
        print("Kobieta")
    else:
        print("Mężczyzna")
    if sprawdz_sume_kontrolna(pesel):
        print("Suma kontrolna zgodna")
    else:
        print("Suma kontrolna niezgodna")
