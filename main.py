from datetime import datetime

gelirler=[]
giderler=[]

def pozitif_tutar_al(mesaj):
    while True:
        try:
            tutar = float(input(mesaj))

            if tutar <= 0:
                print("Sıfırdan büyük bir tutar giriniz!")

            else:
                return tutar

        except ValueError:
            print("Hatalı giriş! Sayısal bir değer giriniz.")

def gelir_ekle():
    tutar = pozitif_tutar_al("Gelir tutarını girininiz: ")
    kategori = input("Gelir kategori: ")
    aciklama = input("Gelir aciklama: ")

    gelir = {
        "tutar": tutar,
        "kategori": kategori,
        "aciklama": aciklama,
        "tarih": datetime.now().strftime("%d.%m.%Y")
    }
    gelirler.append(gelir)
    print("Gelir başarıyla eklendi!")

def gider_ekle():
    tutar = pozitif_tutar_al("Gider tutarını girin: ")
    kategori = input("Gider kategori: ")
    aciklama = input("Gider aciklama: ")

    gider = {
        "tutar": tutar,
        "kategori": kategori,
        "aciklama": aciklama,
         "tarih": datetime.now().strftime("%d.%m.%Y")
    }
    giderler.append(gider)
    print("Gider başarıyla eklendi!")

def islemleri_listele():
    print("\n-Gelirler-")

    for gelir in gelirler:
        print("tutar:", gelir["tutar"],"TL")
        print("kategori:", gelir["kategori"])
        print("aciklama:", gelir["aciklama"])
        print("tarih:", gelir["tarih"])
        print("---")

    print("\n-Giderler-")

    for gider in giderler:
        print("tutar:", gider["tutar"],"TL")
        print("kategori:", gider["kategori"])
        print("aciklama:", gider["aciklama"])
        print("tarih:", gider["tarih"])
        print("---")

def bakiye_goster():
    toplam_gelir = 0
    toplam_gider = 0

    for gelir in gelirler:
        toplam_gelir += gelir["tutar"]

    for gider in giderler:
        toplam_gider += gider["tutar"]

    bakiye = toplam_gelir - toplam_gider
    print("/n-Bakiye Bilgisi-")
    print("Toplam gelir:", toplam_gelir, "TL")
    print("Toplam gider:", toplam_gider, "TL")
    print("Kalan Bakiye:", bakiye, "TL")

def tasarruf_hedefi():
    hedef = pozitif_tutar_al("Tasaruf hedefinizi giriniz: ")
    aylik_birikim = pozitif_tutar_al("Aylık ne kadar biriktirebilirsiniz?:  ")

    if hedef <= 0 or aylik_birikim <= 0:
        print("Sıfırdan büyük değerler giriniz!")

    else:
        ay = hedef / aylik_birikim
        gereken_ay = int(ay)

        if ay > gereken_ay:
            gereken_ay += 1
            print("Hedefinize yaklaşık", gereken_ay, "ayda ulaşabilirsiniz!")

def tasarruf_ilerleme():

    hedef = pozitif_tutar_al("Tasarruf hedefinizi giriniz: ")
    birikim = pozitif_tutar_al("Şu ana kadar ne kadar biriktirdiniz?: ")

    if birikim >= hedef:
        print("Tebrikler! Tasarruf hedefinize ulaştınız!")

    else:
        yuzde = (birikim / hedef) * 100
        kalan = hedef - birikim

        print("\n--- Tasarruf İlerleme Durumu ---")
        print("Tasarruf hedefi:", hedef, "TL")
        print("Mevcut birikim:", birikim, "TL")
        print("İlerleme:", yuzde, "%")
        print("Kalan miktar:", kalan, "TL")





def islem_ara():
    aranan = input("Aramak istediğiniz kelimeyi giriniz: ")
    bulundu = False

    for gelir in gelirler:
        if aranan.lower() in gelir["aciklama"].lower():
            print("Gelir:", gelir)
            bulundu = True

    for gider in giderler:
        if aranan.lower() in gider["aciklama"].lower():
            print("Gider:", gider)
            bulundu = True

    if not bulundu:
        print("Aradığınız işlem bulunamadı!")

def islem_sil():
    print("\n1 - Gelir Sil")
    print("2 - Gider Sil")

    secim = input("Seçiminiz: ")

    if secim == "1":
        liste = gelirler

    elif secim == "2":
        liste = giderler

    else:
        print("Geçersiz seçim!")
        return

    if len(liste) == 0:
        print("Silinecek işlem bulunamadı!")
        return

    for i in range(len(liste)):
        print(i + 1, "-", liste[i])

    try:
        sira = int(input("Silmek istediğiniz işlem numarası: "))

        if 1 <= sira <= len(liste):
            silinen = liste.pop(sira - 1)
            print("İşlem başarıyla silindi!")

        else:
            print("Geçersiz işlem numarası!")

    except ValueError:
        print("Lütfen sayısal bir değer giriniz!")

def kategori_ara():
    kategori = input("Aramak istediğiniz kategoriyi giriniz: ")
    bulundu = False

    for gelir in gelirler:
        if gelir["kategori"].lower() == kategori.lower():
            print("Gelir:", gelir)
            bulundu = True

    for gider in giderler:
        if gider["kategori"].lower() == kategori.lower():
            print("Gider:", gider)
            bulundu = True

    if not bulundu:
        print("Bu kategoride işlem bulunamadı!")

def recursive_toplam(liste, index=0):

    if index == len(liste):
        return 0

    return liste[index]["tutar"] + recursive_toplam(liste, index + 1)

def recursive_hesapla():

    toplam_gelir = recursive_toplam(gelirler)
    toplam_gider = recursive_toplam(giderler)

    print("\n--- Recursive Hesaplama ---")
    print("Toplam Gelir:", toplam_gelir, "TL")
    print("Toplam Gider:", toplam_gider, "TL")
    print("Kalan Bakiye:", toplam_gelir - toplam_gider, "TL")

while True:

    print("\n========== BÜTÇE PLANLAYICISI ==========")
    print("1 - Gelir Ekle")
    print("2 - Gider Ekle")
    print("3 - İşlem Günlüğünü Görüntüle")
    print("4 - Bakiye Görüntüle")
    print("5 - Tasarruf Hedefi")
    print("6 - İşlem Ara")
    print("7 - İşlem Sil")
    print("8 - Kategoriye Göre Ara")
    print("9 - Recursive Toplam Hesapla")
    print("10 - Tasarruf İlerleme Durumu")
    print("11 - Çıkış")
    print("========================================")

    secim = input("Seçiminiz: ")

    if secim == "1":
        gelir_ekle()

    elif secim == "2":
        gider_ekle()

    elif secim == "3":
        islemleri_listele()

    elif secim == "4":
        bakiye_goster()

    elif secim == "5":
        tasarruf_hedefi()

    elif secim == "6":
        islem_ara()

    elif secim == "7":
        islem_sil()

    elif secim == "8":
        kategori_ara()

    elif secim == "9":
        recursive_hesapla()

    elif secim == "10":
         tasarruf_ilerleme()

    elif secim == "11":
        print("Program kapatılıyor. İyi günler!")
        break

    else:
        print("Geçerli bir seçim yapınız!")
