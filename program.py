class Kitap:
    def __init__(self, isim, yazar, yil):
        self.isim = isim
        self.yazar = yazar
        self.yil = yil
    
    def __str__(self):
        return f"Kitap: {self.isim}, Yazar: {self.yazar}, Yıl: {self.yil}"


class Kutuphane:
    def __init__(self):
        self.kitaplar = []
    
    def kitap_ekle(self, kitap):
        self.kitaplar.append(kitap)
    
    def kitap_sil(self, isim):
        for kitap in self.kitaplar[:]:
            if kitap.isim == isim:
                self.kitaplar.remove(kitap)
                return True
        return False
    
    def isme_gore_ara(self, isim):
        sonuc = []
        for kitap in self.kitaplar:
            if kitap.isim.lower() == isim.lower():
                sonuc.append(kitap)
        return sonuc

    # Backwards-compatible convenience method expected by tests
    def kitap_ara(self, isim):
        """Tek bir kitap arar; bulunursa kitap nesnesini, yoksa None döner."""
        sonuclar = self.isme_gore_ara(isim)
        return sonuclar[0] if sonuclar else None
    
    def yazara_gore_ara(self, yazar):
        sonuc = []
        for kitap in self.kitaplar:
            if kitap.yazar.lower() == yazar.lower():
                sonuc.append(kitap)
        return sonuc

    def kitaplari_listele(self):
        """Tüm kitapları liste olarak döner. Ayrıca konsola yazdırma davranışı korunur."""
        if not self.kitaplar:
            print("Kütüphanede kitap yok.")
            return []
        else:
            for kitap in self.kitaplar:
                print(kitap)
            return list(self.kitaplar)

def main():
    kutuphane = Kutuphane()
    
    # ANSI renk kodları
    YELLOW = '\033[93m'
    RESET = '\033[0m'
    
    while True:
        print("\n=== Kütüphane Yönetim Sistemi ===")
        print("1. Kitap Ekle")
        print("2. Kitap Sil")
        print("3. İsme Göre Kitap Ara")
        print("4. Yazara Göre Kitap Ara")
        print("5. Tüm Kitapları Listele")
        print("6. Çıkış")
        
        choice = input(f"\n{YELLOW}Seçiminiz (1-6): {RESET}")
        
        if choice == "1":
            isim = input(f"{YELLOW}Kitap adı: {RESET}")
            yazar = input(f"{YELLOW}Yazar adı: {RESET}")
            yil = input(f"{YELLOW}Yayın yılı: {RESET}")
            kitap = Kitap(isim, yazar, yil)
            kutuphane.kitap_ekle(kitap)
            print(f"'{isim}' kitabı başarıyla eklendi.")
        
        elif choice == "2":
            isim = input(f"{YELLOW}Silmek istediğiniz kitabın adı: {RESET}")
            if kutuphane.kitap_sil(isim):
                print(f"'{isim}' kitabı silindi.")
            else:
                print(f"'{isim}' adında bir kitap bulunamadı.")
        
        elif choice == "3":
            isim = input(f"{YELLOW}Aramak istediğiniz kitabın adı: {RESET}")
            sonuclar = kutuphane.isme_gore_ara(isim)
            if sonuclar:
                print(f"\n{len(sonuclar)} adet kitap bulundu:")
                for kitap in sonuclar:
                    print(f"  - {kitap}")
            else:
                print("Kitap bulunamadı.")
        
        elif choice == "4":
            yazar = input(f"{YELLOW}Aramak istediğiniz yazar adı: {RESET}")
            sonuclar = kutuphane.yazara_gore_ara(yazar)
            if sonuclar:
                print(f"\n{yazar} yazarına ait {len(sonuclar)} adet kitap bulundu:")
                for kitap in sonuclar:
                    print(f"  - {kitap}")
            else:
                print("Bu yazara ait kitap bulunamadı.")
        
        elif choice == "5":
            kutuphane.kitaplari_listele()
        
        elif choice == "6":
            print("Programdan çıkılıyor...")
            break
        
        else:
            print("Geçersiz seçim! Lütfen 1-6 arası bir sayı girin.")


if __name__ == "__main__":
    main()
