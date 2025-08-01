# 🌤️ Hava Durumu Uygulaması

Modern ve kullanıcı dostu bir hava durumu uygulaması. Python ve Tkinter ile geliştirilmiştir.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20|%20macOS%20|%20Linux-lightgrey.svg)

## ✨ Özellikler

### 🌍 Hava Durumu
- **Gerçek zamanlı hava durumu**: Güncel sıcaklık, nem, basınç, rüzgar hızı
- **5 günlük tahmin**: Detaylı haftalık hava durumu
- **Görsel ikonlar**: Her hava durumu için emoji ikonları
- **Türkçe destek**: Hava durumu açıklamaları Türkçe

### 📍 Konum Özellikleri
- **Otomatik konum tespiti**: IP tabanlı konum algılama
- **Koordinat bilgileri**: Enlem/boylam gösterimi
- **Zaman dilimi**: UTC farkı ile yerel saat
- **Gün doğumu/batımı**: Güneş saatleri

### 🗺️ Harita Entegrasyonu
- **Google Maps**: Şehri haritada görüntüleme
- **Hava Radar**: Gerçek zamanlı yağış radarı
- **Uydu Görüntüleri**: Yüksek çözünürlüklü uydu fotoğrafları

### ⭐ Kullanıcı Deneyimi
- **Favori şehirler**: Sık kullanılan şehirleri kaydetme
- **Tema desteği**: Açık/koyu tema seçenekleri
- **Otomatik güncelleme**: 10 dakikada bir veri yenileme
- **Responsive tasarım**: Yeniden boyutlandırılabilir arayüz

## 📦 Kurulum

### Gereksinimler
- Python 3.7 veya üzeri
- `requests` kütüphanesi

### Adım 1: Depoyu Klonlayın
```bash
git clone https://github.com/yourusername/weather-app.git
cd weather-app
```

### Adım 2: Gerekli Kütüphaneleri Yükleyin
```bash
pip install -r requirements.txt
```

### Adım 3: API Anahtarı Alın
1. [OpenWeatherMap](https://openweathermap.org/api) sitesine gidin
2. Ücretsiz hesap oluşturun
3. API anahtarınızı alın

### Adım 4: Uygulamayı Çalıştırın
```bash
python weather_app.py
```

İlk çalıştırmada **Dosya > API Ayarları** menüsünden API anahtarınızı girin.

## 🚀 Kullanım

### Temel Kullanım
1. **Şehir arama**: Şehir adını yazıp Enter'a basın veya 🔍 Ara butonuna tıklayın
2. **Konum tespiti**: 📍 Konumum butonuyla otomatik konum bulma
3. **Favoriler**: ⭐ Favoriye Ekle ile sık kullandığınız şehirleri kaydedin

### Harita Özellikleri
- **🗺️ Google Maps**: Şehri Google Maps'te açar
- **🌧️ Radar**: Hava durumu radarını görüntüler  
- **🛰️ Uydu**: Uydu görüntülerini gösterir

### Tema Değiştirme
**Görünüm** menüsünden açık/koyu tema arasında geçiş yapabilirsiniz.

### Otomatik Güncelleme
**Görünüm > Otomatik Güncelleme** ile her 10 dakikada bir otomatik veri yenileme.

## 📁 Dosya Yapısı

```
weather-app/
├── weather_app.py          # Ana uygulama dosyası
├── requirements.txt        # Python gereksinimleri
├── README.md              # Bu dosya
├── LICENSE                # MIT lisansı
├── .gitignore            # Git ignore dosyası
├── config.json           # API anahtarı (otomatik oluşur)
├── settings.json         # Kullanıcı ayarları (otomatik oluşur)
└── favorites.json        # Favori şehirler (otomatik oluşur)
```

## 🎨 Ekran Görüntüleri

### Açık Tema
![Açık Tema](screenshots/light-theme.png)

### Koyu Tema
![Koyu Tema](screenshots/dark-theme.png)

### Harita Entegrasyonu
![Harita](screenshots/map-integration.png)

## 🔧 Geliştirme

### Katkıda Bulunma
1. Bu depoyu fork edin
2. Yeni bir branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add amazing feature'`)
4. Branch'i push edin (`git push origin feature/amazing-feature`)
5. Pull Request açın

### Hata Bildirimi
Hata bulursanız lütfen [Issues](https://github.com/yourusername/weather-app/issues) sayfasından bildiriniz.

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## 🙏 Teşekkürler

- [OpenWeatherMap](https://openweathermap.org/) - Hava durumu verileri
- [ip-api.com](http://ip-api.com/) - Konum tespiti servisi
- Python Tkinter - GUI framework

## 📞 İletişim

- GitHub: [@Mefe01](https://github.com/Mefe01)
- Email: mefekutlu98@gmail.com


⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!