# ============================================
# TSÜKLITE ÜLESANDED 1–31
# FOR, WHILE, WHILE TRUE
# ============================================

import random
import math

while True:
    print("\n========== TSÜKLITE ÜLESANDED ==========")
    print("Vali ülesanne 1–31")
    print("0 - Lõpeta programm")

    valik = int(input("Sisesta ülesande number: "))     
  

    if valik == 0:
        print("Programm lõpetati!")
        break

    # 1. Sisestatakse 15 arvu.
    # Mitu neist on täisarvud?
    elif valik == 1:
        kogus = 0
        
        for i in range(15):
            arv = float(input("Sisesta arv: "))
            if arv.is_integer():
                kogus += 1

        print("Täisarve kokku:", kogus)

    # 2. Naturaalarvude summa 1 kuni A  
   
    elif valik == 2:
        A = int(input("Sisesta A: "))
        summa = 0

        for i in range(1, A + 1):
            summa += i

        print("Summa:", summa)

    # 3. Kaheksa arvu korrutis (ainult positiivsed)
    elif valik == 3:
        korrutis = 1

        for i in range(8):
            arv = float(input("Sisesta arv: "))
            if arv > 0:
                korrutis *= arv

        print("Positiivsete arvude korrutis:", korrutis)

    # 4. Arvude ruudud 10 kuni 20
    elif valik == 4:
        for i in range(10, 21):
            print(i, "ruudus =", i ** 2)

    # 5. Negatiivsete arvude summa
    elif valik == 5:
        N = int(input("Mitu arvu sisestad? "))
        summa = 0

        for i in range(N):
            arv = float(input("Sisesta arv: "))
            if arv < 0:
                summa += arv

        print("Negatiivsete arvude summa:", summa)

    # 6. Positiivsed, negatiivsed ja nullid
    elif valik == 6:
        N = int(input("Mitu arvu sisestad? "))

        neg = 0
        pos = 0
        null = 0

        for i in range(N):
            arv = float(input("Sisesta arv: "))

            if arv < 0:
                neg += 1
            elif arv > 0:
                pos += 1
            else:
                null += 1

        print("Negatiivseid:", neg)
        print("Positiivseid:", pos)
        print("Nulle:", null)

    # 7. Arvud, mis jaguvad K-ga vahemikus A kuni B
    elif valik == 7:
        A = int(input("Sisesta A: "))
        B = int(input("Sisesta B: "))
        K = int(input("Sisesta K: "))

        if K == 0:
            print("Nulliga jagada ei saa!")
        else:
            for i in range(min(A, B), max(A, B) + 1):
                if i % K == 0:
                    print(i)

    # 8. Tollid ja sentimeetrid
    elif valik == 8:
        for toll in range(1, 21):
            cm = toll * 2.5
            print(toll, "tolli =", cm, "cm")

    # 9. Panga intress 3%
    elif valik == 9:
        S = float(input("Sisesta algsumma: "))
        N = int(input("Sisesta aastate arv: "))

        summa = S

        for i in range(N):
            summa *= 1.03

        print("Summa pärast", N, "aastat:", round(summa, 2), "eurot")

    # 10. Kümme arvupaari
    elif valik == 10:
        for i in range(10):
            a = float(input("Esimene arv: "))
            b = float(input("Teine arv: "))

            if a > b:
                print("Suurem arv:", a)
            elif b > a:
                print("Suurem arv:", b)
            else:
                print("Arvud on võrdsed")

    # 11. Kahekohaliste paaritute arvude korrutis,
    # mis jaguvad juhusliku arvuga
    elif valik == 11:
        K = random.randint(2, 9)
        korrutis = 1
        kogus = 0

        print("Juhuslik arv:", K)

        for i in range(11, 100, 2):
            if i % K == 0:
                korrutis *= i
                kogus += 1

        print("Sobivaid arve:", kogus)
        print("Nende korrutis:", korrutis)

    # 12. Niidukite töötunnid
    elif valik == 12:
        N = int(input("Niidukite arv: "))
        m = float(input("Esimese niiduki töötunnid: "))

        summa = 0

        for i in range(N):
            tunnid = m + i / 6
            summa += tunnid

        print("Kogu brigaadi töötunnid:", summa)

    # 13. Arvud 100 kuni 1000, mis jaguvad 7-ga
    elif valik == 13:
        summa = 0
        kogus = 0

        for i in range(100, 1001):
            if i % 7 == 0:
                print(i)
                summa += i
                kogus += 1

        print("Arvude kogus:", kogus)
        print("Summa:", summa)

    # 14. Arvude 1 kuni N korrutis
    elif valik == 14:
        N = random.randint(1, 10)
        korrutis = 1

        print("Juhuslik N:", N)

        for i in range(1, N + 1):
            korrutis *= i

        print("Korrutis:", korrutis)

    # 15. Kümme rida arvudega 0–9
    elif valik == 15:
        for i in range(10):
            for j in range(10):
                print(j, end=" ")
            print()

    # 16. Diagonaaliga arvude tabel
    elif valik == 16:
        for i in range(9):
            for j in range(9):
                if i == j:
                    print(i + 1, end=" ")
                else:
                    print(0, end=" ")
            print()

    # 17. Kasutaja määratud korrutustabel
    elif valik == 17:
        arv = int(input("Sisesta arv: "))

        for i in range(1, 10):
            print(arv, "*", i, "=", arv * i)

    # 18. Jaguvad 3-ga, aga mitte 5-ga
    elif valik == 18:
        for i in range(20, 51):
            if i % 3 == 0 and i % 5 != 0:
                print(i)

    # 19. Jagamisel 7-ga jääk 1, 2 või 5
    elif valik == 19:
        for i in range(35, 88):
            if i % 7 in (1, 2, 5):
                print(i)

    # 20. Summa arvudest, mis jaguvad 5 või 7-ga
    elif valik == 20:
        summa = 0

        for i in range(1, 51):
            if i % 5 == 0 or i % 7 == 0:
                summa += i

        print("Summa:", summa)

    # 21. Negatiivsete arvude absoluutväärtused
    elif valik == 21:
        for i in range(10):
            arv = float(input("Sisesta arv: "))
            if arv < 0:
                arv = abs(arv)

            print("Tulemus:", arv)

    # 22. Arvude summa, mis jaguvad 17-ga
    elif valik == 22:
        summa = 0

        for i in range(100, 201):
            if i % 17 == 0:
                print(i)
                summa += i

        print("Summa:", summa)

    # 23. Punktid ringi sees
    elif valik == 23:
        N = int(input("Punktide arv: "))
        a = float(input("Ringi keskpunkti x: "))
        b = float(input("Ringi keskpunkti y: "))
        R = float(input("Ringi raadius: "))

        kogus = 0

        for i in range(N):
            x = float(input("Punkti x-koordinaat: "))
            y = float(input("Punkti y-koordinaat: "))

            kaugus = math.sqrt((x - a) ** 2 + (y - b) ** 2)

            if kaugus <= R:
                kogus += 1

        print("Ringi sees olevaid punkte:", kogus)

    # 24. Õpilaste keskmine pikkus
    elif valik == 24:
        N = int(input("Õpilaste arv: "))
        summa = 0

        for i in range(N):
            pikkus = float(input("Sisesta pikkus cm: "))
            summa += pikkus

        if N > 0:
            print("Keskmine pikkus:", summa / N, "cm")
        else:
            print("Õpilasi ei ole")

    # 25. Arvud, mis ei jagu 2, 3 ega 5-ga
    elif valik == 25:
        N = int(input("Sisesta N: "))
        kogus = 0

        for i in range(1, N + 1):
            if i % 2 != 0 and i % 3 != 0 and i % 5 != 0:
                kogus += 1

        print("Sobivaid naturaalarve:", kogus)

    # 26. Kahe kahekohalise arvu ühendamine
    elif valik == 26:
        for A in range(10, 100):
            for B in range(10, 100):
                arv = A * 100 + B

                if arv % (A * B) == 0:
                    print("A =", A, "B =", B, "Arv =", arv)

    # 27. Kaks neljakohalist arvu
    elif valik == 27:
        for A in range(10, 100):
            for B in range(10, 100):
                esimene = A * 100 + B
                teine = B * 100 + A

                if esimene % 99 == 0 and teine % 49 == 0:
                    print("A =", A, "B =", B)
                    print("Esimene arv:", esimene)
                    print("Teine arv:", teine)

    # 28. Mini-loterii
    elif valik == 28:
        salaarv = random.randint(1, 100)
        katsed = 0

        while True:
            arv = int(input("Arva arv 1–100: "))
            katsed += 1

            if arv == salaarv:
                print("Õige vastus!")
                break
            elif arv < salaarv:
                print("Liiga väike!")
            else:
                print("Liiga suur!")

        print("Katsete arv:", katsed)

    # 29. X-kujuline tabel
    elif valik == 29:
        for i in range(9):
            for j in range(9):
                if j == 0 or i == j or (i == 1 and j == 1):
                    print("x", end=" ")
                else:
                    print(0, end=" ")
            print()

    # 30. Arvujadad M-st ja N-st
    elif valik == 30:
        M = random.randint(1, 20)
        N = random.randint(1, 20)

        print("M =", M, "N =", N)

        print("N-st M-ni:")
        samm = 1 if M >= N else -1
        for i in range(N, M + samm, samm):
            print(i, end=" ")

        print("\nM-st N-ni:")
        samm = 1 if N >= M else -1
        for i in range(M, N + samm, samm):
            print(i, end=" ")

        print()

    # 31. Käsnad / kotletid pannil
    elif valik == 31:
        K = int(input("Mitu kotletti on? "))
        M = int(input("Mitu kotletti mahub pannile? "))

        if M <= 0 or K < 0:
            print("Sisesta kehtivad arvud!")
        else:
            tais = K // M
            jaak = K % M

            pannid = tais + (1 if jaak > 0 else 0)

            print("Täis pannitäisi:", tais)
            print("Viimasele pannile jääb:", jaak)
            print("Pannitäisi kokku:", pannid)

    else:
        print("Sellist ülesannet ei ole!")

# ============================================
# PROGRAMMI LÕPP
# ============================================

