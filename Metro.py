import sys

balans = 0.0
borc = 0.0
limit = 100
artirilan = 0
gedis_sayi = 0
history = []

# PIN
for i in range(3):
    if input("PIN: ") == "1234":
        break
else:
    print("Sistem bağlandı")
    sys.exit()

while True:
    print("\n1) Balans 2) Artır 3) Gediş 4) Tarixçə 0) Çıxış")
    secim = input("Seç: ")

    if secim == "1":
        print("Balans:", round(balans,2), "Borc:", round(borc,2))

    elif secim == "2":
        try:
            m = float(input("Məbləğ: "))
            if m <= 0 or artirilan + m > limit:
                print("Xəta!")
                continue

            artirilan += m

            if borc > 0:
                if m >= borc:
                    m -= borc
                    borc = 0
                else:
                    borc -= m
                    m = 0

            balans += m
            history.append(("Artırma", m, balans))

        except:
            print("Xəta!")

    elif secim == "3":
        if gedis_sayi == 0:
            qiymet = 0.40
        elif gedis_sayi <= 3:
            qiymet = 0.36
        else:
            qiymet = 0.30

        if balans >= qiymet:
            balans -= qiymet
            gedis_sayi += 1
            history.append(("Gediş", qiymet, balans))
            print("Keçdi")

        elif 0.30 <= balans < 0.40:
            if input("Təcili? (b): ") == "b":
                balans -= 0.30
                borc += 0.10
                gedis_sayi += 1
                history.append(("Təcili", 0.30, balans))
        else:
            print("Balans azdır")

    elif secim == "4":
        for i in history[-5:]:
            print(i)

    elif secim == "0":
        break

    else:
        print("Yanlış seçim")
