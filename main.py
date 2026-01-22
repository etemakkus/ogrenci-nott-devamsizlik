ogrenciler = []
kayitli_numaralar = set()

ogrenci_sayisi = 0
while True:
    giris = input("Kac adet öğrencigireceksiniz?: ")
    
    if giris.isdigit():
        ogrenci_sayisi = int(giris)
        if ogrenci_sayisi > 0:
            break
        else:
            print("Lutfen 0'dan buyuk bir sayi giriniz.")
    else:
        print("Hatali giris! Lutfen bir sayi giriniz.")

for i in range(ogrenci_sayisi):
    print(f"\n--- {i+1}. Ogrenci Bilgileri ---")
    
    numara = ""
    while True:
        numara = input("Ogrenci Numarasi: ")
        if numara in kayitli_numaralar:
            print("HATA: Bu numara zaten kayitli! Farkli bir numara giriniz.")
        else:
            kayitli_numaralar.add(numara)
            break
    
    ad = input("Ogrenci Adi: ")
    
    print("Notlari giriniz (0-100 arasi):")
    n1 = float(input("1. Vize: "))
    n2 = float(input("2. Vize: "))
    n3 = float(input("3. Final: "))
    
    notlar = (n1, n2, n3)
    
    devamsizlik = int(input("Devamsizlik Sayisi: "))
    
    ortalama = (notlar[0] + notlar[1] + notlar[2]) / 3
    
    durum = ""
    
    if devamsizlik > 5:
        durum = "KALDI (Devamsizlik)"
    elif ortalama >= 60:
        durum = "GECTI"
    else:
        durum = "KALDI (Ortalama Dusuk)"
    
    yeni_ogrenci = {
        "no": numara,
        "ad": ad,
        "notlar": notlar,
        "devamsizlik": devamsizlik,
        "ortalama": ortalama,
        "durum": durum
    }
    
    ogrenciler.append(yeni_ogrenci)
    print(f"{ad} sisteme basariyla eklendi.")

print("\n" + "="*50)
print("             SINIF LISTESI VE DURUMLAR")
print("="*50)

for ogr in ogrenciler:
    print(f"No: {ogr['no']} | Ad: {ogr['ad']}")
    print(f"Notlar: {ogr['notlar']} | Ort: {ogr['ortalama']:.2f}")
    print(f"Devamsizlik: {ogr['devamsizlik']} | Durum: {ogr['durum']}")
    print("-" * 50)

en_yuksek_ort = -1
en_basarili_isim = ""

for ogr in ogrenciler:
    if ogr['ortalama'] > en_yuksek_ort:
        en_yuksek_ort = ogr['ortalama']
        en_basarili_isim = ogr['ad']

print(f"\nSINIFIN BIRINCISI: {en_basarili_isim}")
print(f"Ortalamasi: {en_yuksek_ort:.2f}")

print("\n" + "*"*40)
print("BILGI YARISMASI (MINI QUIZ)")
print("*"*40)

quiz_puani = 0

print("\n1) Python'da ayni elemandan birden fazla barindirmayan yapi hangisidir?")
print("a) list")
print("b) set")
print("c) tuple")
print("d) dict")
cvp1 = input("Cevabiniz (a/b/c/d): ")
if cvp1 == "b":
    print("Dogru!")
    quiz_puani += 20
else:
    print("Yanlis! Dogru cevap: b")

print("\n2) Hangisi degistirilemez (immutable) bir veri tipidir?")
print("a) list")
print("b) dict")
print("c) tuple")
print("d) set")
cvp2 = input("Cevabiniz (a/b/c/d): ")
if cvp2 == "c":
    print("Dogru!")
    quiz_puani += 20
else:
    print("Yanlis! Dogru cevap: c")

print("\n3) Anahtar-Deger (Key-Value) eslesmesi hangisinde vardir?")
print("a) dict")
print("b) set")
print("c) list")
print("d) tuple")
cvp3 = input("Cevabiniz (a/b/c/d): ")
if cvp3 == "a":
    print("Dogru!")
    quiz_puani += 20
else:
    print("Yanlis! Dogru cevap: a")

print("\n4) Ondalikli sayilari (virgullu) tutan veri tipi hangisidir?")
print("a) int")
print("b) str")
print("c) bool")
print("d) float")
cvp4 = input("Cevabiniz (a/b/c/d): ")
if cvp4 == "d":
    print("Dogru!")
    quiz_puani += 20
else:
    print("Yanlis! Dogru cevap: d")

print("\n5) Bir kod blogunu belli bir kosul saglandigi surece calistiran yapi hangisidir?")
print("a) if")
print("b) while")
print("c) def")
print("d) class")
cvp5 = input("Cevabiniz (a/b/c/d): ")
if cvp5 == "b":
    print("Dogru!")
    quiz_puani += 20
else:
    print("Yanlis! Dogru cevap: b")

print("\n" + "="*30)
print(f"QUIZ SONUCU: {quiz_puani} / 100 Puan")
print("="*30)
input("\nCikmak icin Enter'a basin...")