#GÖREV 2 | Zırh Onarım Robotu (15 dk)

# İstenen: Geminin zırhına verilen miktarda onarım uygula. Zırh en fazla 100 olsun.

# ⭐ Bonus – Hasarlı Gemi Uyarısı

# Zırh onarım sonrasında 30'un altında kalırsa uyarı göster.

# zirh_onar diye fonksiyon oluşturcaksınız.
# zirgh ve miktar adında 2 parametre alıcak



def zirh_onar(zirh, miktar):
    zirh = min(zirh + miktar, 100)
    return zirh


zirh = int(input("Geminin zırhı: "))
miktar = int(input("Onarım miktarı: "))

print("Yeni zırh:", zirh_onar(zirh, miktar))
