

from abc import ABC, abstractmethod

# 1. Temel/Soyut Sınıf (Abstraction)
class Kisi(ABC):
    def __init__(self, ad, soyad, tc_no):
        self.ad = ad
        self.soyad = soyad
        # Kapsülleme (Encapsulation): __ ile değişkeni private yapıyoruz.
        self.__tc_no = tc_no

    # TC No için Getter metodu
    def get_tc_no(self):     
        return self.__tc_no

    # Çok biçimlilik (Polymorphism) için soyut bir metot tanımlıyoruz
    @abstractmethod
    def bilgileri_goster(self):
        pass

# 2. Hasta Sınıfı (Kisi sınıfından kalıtım alıyor)
class Hasta(Kisi):
    def __init__(self, ad, soyad, tc_no, hasta_id):
        super().__init__(ad, soyad, tc_no)
        self.hasta_id = hasta_id

    # Polymorphism: Temel sınıftaki metodu hasta için özelleştiriyoruz
    def bilgileri_goster(self):
        return f"Hasta ID: {self.hasta_id} - İsim: {self.ad} {self.soyad}"

# 3. Doktor Sınıfı (Kisi sınıfından kalıtım alıyor)
class Doktor(Kisi):
    def __init__(self, ad, soyad, tc_no, brans):
        super().__init__(ad, soyad, tc_no)
        self.brans = brans  # Bölüm/Branş bilgisi

    # Polymorphism: Temel sınıftaki metodu doktor için özelleştiriyoruz
    def bilgileri_goster(self):
        return f"Uzmanlık: [{self.brans}] - Dr. {self.ad} {self.soyad}"

class Randevu:
    def __init__(self, hasta, doktor, tarih, saat):
        self.hasta = hasta      # Hasta nesnesi
        self.doktor = doktor    # Doktor nesnesi
        self.tarih = tarih      # Örn: "2026-06-01"
        self.saat = saat        # Örn: "14:00"

    def randevu_bilgisi(self):
        return f"Tarih: {self.tarih} | Saat: {self.saat} -> {self.hasta.ad} {self.hasta.soyad} ekolünden, {self.doktor.ad} {self.doktor.soyad} hocaya randevulu."
     

import json
import os

class HastaneSistemi:
    def __init__(self):
        # Tüm verileri tutacağımız listeler (Zorunlu yapı)
        self.hastalar = []
        self.doktorlar = []
        self.randevular = []
        # Program başlar başlamaz eski verileri dosyadan yükle
        self.verileri_yukle()

    # 1. Hasta Ekleme
    def hasta_ekle(self, ad, soyad, tc_no):
        # Basit bir ID ataması (Mevcut hasta sayısı + 1)
        hasta_id = len(self.hastalar) + 1
        yeni_hasta = Hasta(ad, soyad, tc_no, hasta_id)
        self.hastalar.append(yeni_hasta)
        print(f" {ad} {soyad} isimli hasta başarıyla sisteme eklendi. (ID: {hasta_id})")

    # 2. Doktor Ekleme
    def doktor_ekle(self, ad, soyad, tc_no, brans):
        yeni_doktor = Doktor(ad, soyad, tc_no, brans)
        self.doktorlar.append(yeni_doktor)
        print(f" Dr. {ad} {soyad} ({brans}) başarıyla sisteme eklendi.")

    # 3. Doktorları Listeleme
    def doktorlari_listele(self):
        if not self.doktorlar:
            print(" Sistemde kayıtlı doktor bulunmamaktadır.")
            return
        print("\n--- KAYITLI DOKTORLAR ---")
        for dr in self.doktorlar:
            print(dr.bilgileri_goster()) # Polymorphism kullanımı

    # 4. Hasta Bilgilerini Görüntüleme
    def hasta_görüntüle(self, hasta_id):
        for hasta in self.hastalar:
            if hasta.hasta_id == hasta_id:
                print(f"\n--- HASTA BİLGİSİ ---")
                print(hasta.bilgileri_goster())
                return
        print(f" ID: {hasta_id} olan bir hasta bulunamadı.")

    # 5. Branşa Göre Doktor Arama
    def bransa_göre_doktor_ara(self, brans):
        bulunanlar = [dr for dr in self.doktorlar if dr.brans.lower() == brans.lower()]
        if not bulunanlar:
            print(f" {brans} branşında doktor bulunamadı.")
            return
        print(f"\n--- {brans.upper()} BÖLÜMÜ DOKTORLARI ---")
        for dr in bulunanlar:
            print(f"- Dr. {dr.ad} {dr.soyad}")

    # 6. Randevu Oluşturma (Kritik Saat Kontrolü Dahil)
    def randevu_olustur(self, hasta_id, dr_ad_soyad, tarih, saat):
        # Hasta kontrolü
        hasta = None
        for h in self.hastalar:
            if h.hasta_id == hasta_id:
                hasta = h
                break
        if not hasta:
            print(" Geçersiz Hasta ID! Önce hastayı kaydetmelisiniz.")
            return

        # Doktor kontrolü
        doktor = None
        for d in self.doktorlar:
            isim_tam = f"{d.ad} {d.soyad}".lower()
            if isim_tam == dr_ad_soyad.lower():
                doktor = d
                break
        if not doktor:
            print(" Belirtilen isimde bir doktor bulunamadı.")
            return

        # ÇAKIŞMA KONTROLÜ (Aynı doktora, aynı tarih ve saatte randevu var mı?)
        for r in self.randevular:
            if r.doktor == doktor and r.tarih == tarih and r.saat == saat:
                print(f" HATA: Dr. {doktor.ad} {doktor.soyad} için {tarih} günü saat {saat} zaten dolu!")
                return

        # Sorun yoksa randevuyu oluştur
        yeni_randevu = Randevu(hasta, doktor, tarih, saat)
        self.randevular.append(yeni_randevu)
        print(f"Randevu başarıyla oluşturuldu! ({tarih} - {saat})")

    # 7. Randevuları Listeleme
    def randevulari_listele(self):
        if not self.randevular:
            print("Sistemde aktif randevu bulunmamaktadır.")
            return
        print("\n--- AKTİF RANDEVULAR ---")
        for r in self.randevular:
            print(r.randevu_bilgisi())

    # 8. Randevu İptal Etme
    def randevu_iptal_et(self, hasta_id, tarih):
        for r in self.randevular:
            if r.hasta.hasta_id == hasta_id and r.tarih == tarih:
                self.randevular.remove(r)
                print(f"{tarih} tarihli randevu başarıyla iptal edildi.")
                return
        print(" Belirtilen kriterlere uygun bir randevu bulunamadı.")

    # 9. JSON Dosyasına Verileri Kaydetme
    def verileri_kaydet(self):
        veri_paketi = {
            "hastalar": [{"ad": h.ad, "soyad": h.soyad, "tc": h.get_tc_no(), "id": h.hasta_id} for h in self.hastalar],
            "doktorlar": [{"ad": d.ad, "soyad": d.soyad, "tc": d.get_tc_no(), "brans": d.brans} for d in self.doktorlar],
            "randevular": [
                {"hasta_id": r.hasta.hasta_id, "dr_isim": f"{r.doktor.ad} {r.doktor.soyad}", "tarih": r.tarih, "saat": r.saat}
                for r in self.randevular
            ]
        }
        with open("hastane_veri.json", "w", encoding="utf-8") as f:
            json.dump(veri_paketi, f, ensure_ascii=False, indent=4)
        print(" Tüm veriler 'hastane_veri.json' dosyasına başarıyla kaydedildi.")

    # 10. JSON Dosyasından Verileri Yükleme
    def verileri_yukle(self):
        if not os.path.exists("hastane_veri.json"):
            return # Dosya yoksa işlem yapma, boş başlasın

        try:
            with open("hastane_veri.json", "r", encoding="utf-8") as f:
                veri = json.load(f)

                # Hastaları yükle
                for h in veri.get("hastalar", []):
                    self.hastalar.append(Hasta(h["ad"], h["soyad"], h["tc"], h["id"]))

                # Doktorları yükle
                for d in veri.get("doktorlar", []):
                    self.doktorlar.append(Doktor(d["ad"], d["soyad"], d["tc"], d["brans"]))

                # Randevuları yükle
                for r in veri.get("randevular", []):
                    # İlgili hasta ve doktor nesnelerini bulup eşleştiriyoruz
                    hasta_obj = next((h for h in self.hastalar if h.hasta_id == r["hasta_id"]), None)
                    doktor_obj = next((d for d in self.doktorlar if f"{d.ad} {d.soyad}".lower() == r["dr_isim"].lower()), None)
                    if hasta_obj and doktor_obj:
                        self.randevular.append(Randevu(hasta_obj, doktor_obj, r["tarih"], r["saat"]))
            print(" Eski veriler dosyadan başarıyla yüklendi!")
        except Exception as e:
            print(f" Veri yüklenirken bir hata oluştu: {e}")
     

def menu():
    # Sistem nesnesini oluşturuyoruz (Dosyadan verileri otomatik yükleyecek) [cite: 9, 44]
    sistem = HastaneSistemi()

    while True:
        print("\n=======================================")
        print("       HASTANE RANDEVU SİSTEMİ       ") # [cite: 34]
        print("=======================================")
        print("1- Hasta Ekle") #
        print("2- Doktor Ekle") #
        print("3- Doktorları Listele") # [cite: 37]
        print("4- Hasta Bilgilerini Görüntüle") # [cite: 38]
        print("5- Randevu Oluştur") #
        print("6- Randevuları Listele") # [cite: 40]
        print("7- Randevu İptal Et") # [cite: 41]
        print("8- Branşa Göre Doktor Ara") # [cite: 42]
        print("9- Verileri Kaydet") #
        print("10- Verileri Yükle") # [cite: 44]
        print("0- Çıkış") # [cite: 45]
        print("=======================================")

        # Try-Except ile Hata Yönetimi (Kullanıcı harf girerse program çökmez) [cite: 19]
        try:
            secim = input("Lütfen yapmak istediğiniz işlemi seçin (0-10): ")

            if secim == "1":
                ad = input("Hasta Adı: ")
                soyad = input("Hasta Soyadı: ")
                tc = input("Hasta TC No: ")
                sistem.hasta_ekle(ad, soyad, tc)

            elif secim == "2":
                ad = input("Doktor Adı: ")
                soyad = input("Doktor Soyadı: ")
                tc = input("Doktor TC No: ")
                brans = input("Doktor Branşı (Örn: Dahiliye, Göz): ")
                sistem.doktor_ekle(ad, soyad, tc, brans)

            elif secim == "3":
                sistem.doktorlari_listele()

            elif secim == "4":
                id_girdi = int(input("Görüntülemek istediğiniz Hasta ID: "))
                sistem.hasta_görüntüle(id_girdi)

            elif secim == "5":
                id_girdi = int(input("Hasta ID: "))
                dr_isim = input("Doktor Adı Soyadı: ")
                tarih = input("Tarih (GG.AA.YYYY): ")
                saat = input("Saat (SS:DD): ")
                sistem.randevu_olustur(id_girdi, dr_isim, tarih, saat) # Tarih-saat ve çakışma kontrolü içeride yapılıyor [cite: 49, 50]

            elif secim == "6":
                sistem.randevulari_listele()

            elif secim == "7":
                id_girdi = int(input("Hasta ID: "))
                tarih = input("İptal edilecek randevunun tarihi (GG.AA.YYYY): ")
                sistem.randevu_iptal_et(id_girdi, tarih)

            elif secim == "8":
                brans = input("Aranacak Branş: ")
                sistem.bransa_göre_doktor_ara(brans)

            elif secim == "9":
                sistem.verileri_kaydet()

            elif secim == "10":
                sistem.verileri_yukle()

            elif secim == "0":
                # Çıkarken verileri otomatik kaydetmek iyi bir pratiktir
                sistem.verileri_kaydet()
                print(" Sistemden çıkış yapıldı. Sağlıklı günler dileriz!")
                break

            else:
                print(" Geçersiz seçim! Lütfen 0 ile 10 arasında bir sayı giriniz.")

        except ValueError:
            print("HATA: Lütfen sayısal bir değer giriniz!") # [cite: 19]
        except Exception as e:
            print(f" Beklenmedik bir hata oluştu: {e}") # [cite: 19]

# Programı tetiklemek için fonksiyonu çağırıyoruz
menu()
     
=======================================
       HASTANE RANDEVU SİSTEMİ       
=======================================
1- Hasta Ekle
2- Doktor Ekle
3- Doktorları Listele
4- Hasta Bilgilerini Görüntüle
5- Randevu Oluştur
6- Randevuları Listele
7- Randevu İptal Et
8- Branşa Göre Doktor Ara
9- Verileri Kaydet
10- Verileri Yükle
0- Çıkış
=======================================