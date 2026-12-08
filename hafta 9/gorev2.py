# GÖREV 2 | Yakıt Kontrol Fonksiyonu (15 dk)

# İstenen: Yakıt 5 veya üzerindeyse "Uçuşa hazır", değilse "Yetersiz yakıt" sonucunu döndüren fonksiyon yaz.

def yakit_kontrol(yakit):
    if yakit >= 5:
        return "Uçuşa hazır"
    else:
        return "Yetersiz yakıt"
yakit = int(input("Yakıt miktarını girin: "))

print(yakit_kontrol(yakit))  