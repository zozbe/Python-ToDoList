"""
Görev Yönetim Uygulaması (To-Do List)
Bu uygulama, kullanıcının görevlerini eklemesine, görüntülemesine, 
düzenlemesine ve silmesine olanak tanıyan konsol tabanlı bir uygulamadır.
"""

# Global değişken - görev listesi
gorevler = []

def ana_menu():
    """Ana menüyü görüntüler ve kullanıcı seçimini döndürür."""
    print("\n" + "="*50)
    print("         GÖREV YÖNETİM UYGULAMASI")
    print("="*50)
    print("1. Görevleri Listele")
    print("2. Yeni Görev Ekle")
    print("3. Görev Düzenle")
    print("4. Görev Sil")
    print("5. Çıkış")
    print("-"*50)
    
    try:
        secim = int(input("Lütfen bir seçenek girin (1-5): "))
        return secim
    except ValueError:
        print("\n HATA: Lütfen geçerli bir sayı girin!")
        return None

def gorevleri_listele():
    """Mevcut görevleri numaralandırılmış olarak listeler."""
    print("\n" + "="*40)
    print("         GÖREV LİSTESİ")
    print("="*40)
    
    if not gorevler:
        print(" Henüz hiç görev eklenmemiş.")
        print("Yeni görev eklemek için menüden '2' seçeneğini kullanın.")
    else:
        for i, gorev in enumerate(gorevler, 1):
            print(f"{i}. {gorev}")
        print(f"\nToplam {len(gorevler)} görev bulunuyor.")
    
    print("-"*40)

def gorev_ekle():
    """Kullanıcının yeni görev eklemesini sağlar."""
    print("\n" + "="*40)
    print("         YENİ GÖREV EKLE")
    print("="*40)
    
    while True:
        yeni_gorev = input("Yeni görev: ").strip()
        
        if yeni_gorev:
            gorevler.append(yeni_gorev)
            print(f" '{yeni_gorev}' görevi başarıyla eklendi!")
            gorevleri_kaydet()
            break
        else:
            print(" HATA: Görev boş bırakılamaz! Lütfen geçerli bir görev girin.")
    
    print("-"*40)

def gorev_sil():
    """Kullanıcının görevleri numaralarına göre silmesini sağlar."""
    print("\n" + "="*40)
    print("         GÖREV SİL")
    print("="*40)
    
    if not gorevler:
        print(" Silinecek görev bulunmuyor.")
        return
    
    gorevleri_listele()
    
    try:
        gorev_no = int(input("\nSilmek istediğiniz görevin numarasını girin: "))
        
        if 1 <= gorev_no <= len(gorevler):
            silinen_gorev = gorevler.pop(gorev_no - 1)
            print(f" '{silinen_gorev}' görevi başarıyla silindi!")
            gorevleri_kaydet()
        else:
            print(f" HATA: Geçersiz görev numarası! 1-{len(gorevler)} arasında bir sayı girin.")
    
    except ValueError:
        print(" HATA: Lütfen geçerli bir sayı girin!")
    
    print("-"*40)

def gorev_duzenle():
    """Kullanıcının görevleri numaralarına göre düzenlemesini sağlar."""
    print("\n" + "="*40)
    print("         GÖREV DÜZENLE")
    print("="*40)
    
    if not gorevler:
        print(" Düzenlenecek görev bulunmuyor.")
        return
    
    gorevleri_listele()
    
    try:
        gorev_no = int(input("\nDüzenlemek istediğiniz görevin numarasını girin: "))
        
        if 1 <= gorev_no <= len(gorevler):
            eski_gorev = gorevler[gorev_no - 1]
            print(f"Mevcut görev: {eski_gorev}")
            
            while True:
                yeni_gorev = input("Yeni görev metni: ").strip()
                
                if yeni_gorev:
                    gorevler[gorev_no - 1] = yeni_gorev
                    print(f" Görev başarıyla güncellendi!")
                    print(f"Eski: {eski_gorev}")
                    print(f"Yeni: {yeni_gorev}")
                    gorevleri_kaydet()
                    break
                else:
                    print(" HATA: Yeni görev metni boş bırakılamaz!")
        else:
            print(f" HATA: Geçersiz görev numarası! 1-{len(gorevler)} arasında bir sayı girin.")
    
    except ValueError:
        print(" HATA: Lütfen geçerli bir sayı girin!")
    
    print("-"*40)

def gorevleri_kaydet():
    """Görevleri 'gorevler.txt' dosyasına kaydeder."""
    try:
        with open("gorevler.txt", "w", encoding="utf-8") as dosya:
            for gorev in gorevler:
                dosya.write(gorev + "\n")
        print(" Görevler dosyaya kaydedildi.")
    
    except IOError as e:
        print(f" HATA: Görevler kaydedilirken bir hata oluştu: {e}")
    except Exception as e:
        print(f" HATA: Beklenmeyen bir hata oluştu: {e}")

def gorevleri_yukle():
    """Program başladığında görevleri 'gorevler.txt' dosyasından okur."""
    global gorevler
    
    try:
        with open("gorevler.txt", "r", encoding="utf-8") as dosya:
            gorevler = [satir.strip() for satir in dosya.readlines() if satir.strip()]
        
        if gorevler:
            print(f" {len(gorevler)} görev dosyadan yüklendi.")
        else:
            print(" Dosya boş, yeni görev listesi oluşturuldu.")
    
    except FileNotFoundError:
        print(" Görev dosyası bulunamadı, yeni görev listesi oluşturuldu.")
        gorevler = []
    
    except IOError as e:
        print(f" HATA: Dosya okuma hatası: {e}")
        print("Yeni görev listesi oluşturuldu.")
        gorevler = []
    
    except Exception as e:
        print(f" HATA: Beklenmeyen bir hata oluştu: {e}")
        print("Yeni görev listesi oluşturuldu.")
        gorevler = []

def cikis():
    """Uygulamadan çıkış yapar."""
    print("\n" + "="*40)
    print("         ÇIKIŞ")
    print("="*40)
    print(" Son değişiklikler kaydediliyor...")
    gorevleri_kaydet()
    print(" Görev Yönetim Uygulamasını kullandığınız için teşekkürler!")
    print(" Tüm görevleriniz 'gorevler.txt' dosyasına kaydedildi.")
    print("="*40)

def main():
    """Ana program döngüsü."""
    print(" Görev Yönetim Uygulaması başlatılıyor...")
    
    # Program başladığında görevleri yükle
    gorevleri_yukle()
    
    while True:
        secim = ana_menu()
        
        if secim == 1:
            gorevleri_listele()
        
        elif secim == 2:
            gorev_ekle()
        
        elif secim == 3:
            gorev_duzenle()
        
        elif secim == 4:
            gorev_sil()
        
        elif secim == 5:
            cikis()
            break
        
        elif secim is None:
            # Geçersiz girdi durumu (ValueError yakalandı)
            continue
        
        else:
            print(f"\n HATA: Geçersiz seçim '{secim}'!")
            print("Lütfen 1-5 arasında bir sayı girin.")
        
        # Kullanıcının devam etmesi için bekleme
        input("\nDevam etmek için Enter tuşuna basın...")

if __name__ == "__main__":
    main() 