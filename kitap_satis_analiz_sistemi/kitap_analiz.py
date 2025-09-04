import random
import statistics
from typing import List, Dict, Any

# Veri setimiz
kitaplar = [
    {"isim": "Veri Bilimi 101", "yazar": "Ali", "tur": "Bilim", "satis": 1200, "yil": 2021},
    {"isim": "Python ile Yapay Zeka", "yazar": "Ayşe", "tur": "Bilim", "satis": 950, "yil": 2020},
    {"isim": "İstatistik Temelleri", "yazar": "Ali", "tur": "Akademik", "satis": 700, "yil": 2019},
    {"isim": "Makine Öğrenmesi", "yazar": "Can", "tur": "Bilim", "satis": 1800, "yil": 2022},
    {"isim": "Veri Görselleştirme", "yazar": "Deniz", "tur": "Sanat", "satis": 400, "yil": 2018},
    {"isim": "Matematiksel Modelleme", "yazar": "Ali", "tur": "Akademik", "satis": 1500, "yil": 2021},
    {"isim": "Bilgi Toplumu", "yazar": "Ayşe", "tur": "Sosyal", "satis": 600, "yil": 2022}
]

# 1. Fonksiyonlar
def en_cok_satan(kitaplar: List[Dict]) -> Dict:
    """En çok satan kitabı bulur - bu sanki çok satanlar listesinin zirvesi gibi!"""
    return max(kitaplar, key=lambda x: x["satis"])

def yazar_satislari(kitaplar: List[Dict]) -> Dict:
    """Yazarların toplam satışlarını hesaplar - kim daha popüler görelim"""
    yazar_satis = {}
    for kitap in kitaplar:
        yazar = kitap["yazar"]
        satis = kitap["satis"]
        yazar_satis[yazar] = yazar_satis.get(yazar, 0) + satis
    return yazar_satis

# 2. Liste ve Küme İşlemleri
def turleri_bul(kitaplar: List[Dict]) -> set:
    """Tüm kitap türlerini bulur - çeşitliliği görmek güzel"""
    return {kitap["tur"] for kitap in kitaplar}

def bin_ustu_satanlar(kitaplar: List[Dict]) -> List[str]:
    """1000'den fazla satan kitaplar - bestseller'larımız bunlar!"""
    return [kitap["isim"] for kitap in kitaplar if kitap["satis"] > 1000]

# 3. Lambda/Filter/Map Kullanımı
def filtrele_2020_sonrasi(kitaplar: List[Dict]) -> List[Dict]:
    """2020'den sonra çıkan kitaplar - pandemi sonrası yayınlar"""
    return list(filter(lambda x: x["yil"] > 2020, kitaplar))

def satislari_artir(kitaplar: List[Dict]) -> List[float]:
    """Satışları %10 artır - hayali bir büyüme senaryosu"""
    return list(map(lambda x: x["satis"] * 1.1, kitaplar))

def sirala_azalan(kitaplar: List[Dict]) -> List[Dict]:
    """Satışa göre azalan sıralama - en başarılıdan en az başarılıya"""
    return sorted(kitaplar, key=lambda x: x["satis"], reverse=True)

# 4. İstatistiksel Analiz
def istatistiksel_analiz(kitaplar: List[Dict]) -> Dict:
    """Çeşitli istatistiksel metrikler hesaplar"""
    satis_listesi = [kitap["satis"] for kitap in kitaplar]
    
    # En çok satış yapan türü bul
    tur_satis = {}
    for kitap in kitaplar:
        tur = kitap["tur"]
        satis = kitap["satis"]
        tur_satis[tur] = tur_satis.get(tur, 0) + satis
    
    en_populer_tur = max(tur_satis, key=tur_satis.get)
    
    return {
        "ortalama_satis": statistics.mean(satis_listesi),
        "standart_sapma": statistics.stdev(satis_listesi),
        "en_populer_tur": en_populer_tur
    }

# 5. Ekstra: Train/Test Simülasyonu
def train_test_ayir(kitaplar: List[Dict]) -> Dict:
    """Veriyi eğitim ve test setlerine ayırır"""
    # Rastgele karıştır
    karisik_kitaplar = random.sample(kitaplar, len(kitaplar))
    
    # %70 train, %30 test
    split_index = int(len(karisik_kitaplar) * 0.7)
    train_set = karisik_kitaplar[:split_index]
    test_set = karisik_kitaplar[split_index:]
    
    return {"train": train_set, "test": test_set}

def train_test_analiz(kitaplar: List[Dict]) -> Dict:
    """Eğitim ve test setleri üzerinde analiz yapar"""
    # Veriyi ayır
    sets = train_test_ayir(kitaplar)
    train_set = sets["train"]
    test_set = sets["test"]
    
    # Train seti analizi - yazarların ortalama satışları
    yazar_toplam = {}
    yazar_sayisi = {}
    
    for kitap in train_set:
        yazar = kitap["yazar"]
        satis = kitap["satis"]
        yazar_toplam[yazar] = yazar_toplam.get(yazar, 0) + satis
        yazar_sayisi[yazar] = yazar_sayisi.get(yazar, 0) + 1
    
    yazar_ortalamalari = {yazar: yazar_toplam[yazar] / yazar_sayisi[yazar] 
                         for yazar in yazar_toplam}
    
    # Test seti analizi - hangi kitaplar ortalamanın üzerinde
    ortalamanin_ustundekiler = []
    for kitap in test_set:
        yazar = kitap["yazar"]
        if yazar in yazar_ortalamalari and kitap["satis"] > yazar_ortalamalari[yazar]:
            ortalamanin_ustundekiler.append(kitap["isim"])
    
    return {
        "train_ornek_sayisi": len(train_set),
        "test_ornek_sayisi": len(test_set),
        "yazar_ortalamalari": yazar_ortalamalari,
        "ortalamanin_ustundeki_kitaplar": ortalamanin_ustundekiler,
        "basari_orani": len(ortalamanin_ustundekiler) / len(test_set) * 100 if test_set else 0
    }

# Ana çalıştırma fonksiyonu
def main():
    print(" KİTAP SATIŞ ANALİZ SİSTEMİ ")
    print("=" * 50)
    
    # 1. Fonksiyonlar
    print("\n1. EN ÇOK SATAN KİTAP:")
    en_cok = en_cok_satan(kitaplar)
    print(f"    {en_cok['isim']} - {en_cok['satis']} satış")
    
    print("\n2. YAZAR SATIŞLARI:")
    yazar_satis = yazar_satislari(kitaplar)
    for yazar, satis in yazar_satis.items():
        print(f"    {yazar}: {satis} satış")
    
    # 2. Liste ve Küme İşlemleri
    print(f"\n3. TÜM TÜRLER: {turleri_bul(kitaplar)}")
    
    print("\n4. 1000'DEN FAZLA SATAN KİTAPLAR:")
    bestsellerlar = bin_ustu_satanlar(kitaplar)
    for kitap in bestsellerlar:
        print(f"    {kitap}")
    
    # 3. Lambda/Filter/Map
    print("\n5. 2020 SONRASI KİTAPLAR:")
    yeni_kitaplar = filtrele_2020_sonrasi(kitaplar)
    for kitap in yeni_kitaplar:
        print(f"    {kitap['isim']} ({kitap['yil']})")
    
    # 4. İstatistiksel Analiz
    print("\n6. İSTATİSTİKSEL ANALİZ:")
    istatistikler = istatistiksel_analiz(kitaplar)
    print(f"    Ortalama Satış: {istatistikler['ortalama_satis']:.1f}")
    print(f"    Standart Sapma: {istatistikler['standart_sapma']:.1f}")
    print(f"    En Popüler Tür: {istatistikler['en_populer_tur']}")
    
    # 5. Train/Test Analizi
    print("\n7. TRAIN/TEST ANALİZİ:")
    analiz_sonucu = train_test_analiz(kitaplar)
    print(f"    Eğitim Seti: {analiz_sonucu['train_ornek_sayisi']} kitap")
    print(f"    Test Seti: {analiz_sonucu['test_ornek_sayisi']} kitap")
    
    print("\n    Yazar Ortalamaları:")
    for yazar, ortalama in analiz_sonucu['yazar_ortalamalari'].items():
        print(f"      {yazar}: {ortalama:.1f} ortalama satış")
    
    print(f"\n    Ortalamanın Üstündeki Kitaplar:")
    if analiz_sonucu['ortalamanin_ustundeki_kitaplar']:
        for kitap in analiz_sonucu['ortalamanin_ustundeki_kitaplar']:
            print(f"       {kitap}")
    else:
        print("       Hiçbir kitap ortalamanın üzerinde değil")
    
    print(f"\n    Başarı Oranı: {analiz_sonucu['basari_orani']:.1f}%")
    
    # Kişisel yorum
    print("\n" + "=" * 50)
    print(" YORUM:")
    print("Veri seti küçük olduğu için train/test sonuçları her çalıştırmada")
    print("değişebilir. Ancak genel olarak 'Bilim' türündeki kitapların daha")
    print("popüler olduğu ve Ali'nin en çok satan yazar olduğu görülüyor.")
    print("2020 sonrası kitapların satışlarının daha yüksek olması dikkat çekici.")

if __name__ == "__main__":
    main()