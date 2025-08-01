# 🚀 Kurulum ve Yapılandırma Kılavuzu

Bu kılavuz, Hava Durumu Uygulamasını adım adım kurmanız için hazırlanmıştır.

## 📋 Sistem Gereksinimleri

### Minimum Gereksinimler
- **Python**: 3.7 veya üzeri
- **İşletim Sistemi**: Windows 10, macOS 10.15, Ubuntu 18.04 veya üzeri
- **RAM**: 512 MB
- **Disk Alanı**: 50 MB
- **İnternet Bağlantısı**: Hava durumu verilerini almak için gerekli

### Önerilen Gereksinimler
- **Python**: 3.9 veya üzeri
- **RAM**: 1 GB veya üzeri
- **Ekran Çözünürlüğü**: 1024x768 veya üzeri

## 🔧 Adım Adım Kurulum

### 1. Python Kurulumu

#### Windows
1. [python.org](https://www.python.org/downloads/) adresinden Python'u indirin
2. Kurulum sırasında "Add Python to PATH" seçeneğini işaretleyin
3. Kurulumu tamamlayın

#### macOS
```bash
# Homebrew ile
brew install python

# Veya python.org'dan direkt indirin
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3 python3-pip
```

### 2. Projeyi İndirme

#### Git ile (Önerilen)
```bash
git clone https://github.com/yourusername/weather-app.git
cd weather-app
```

#### Zip olarak indirme
1. GitHub sayfasından "Code" > "Download ZIP" tıklayın
2. ZIP dosyasını çıkarın
3. Terminal/komut satırını açıp klasöre gidin

### 3. Sanal Ortam Oluşturma (Opsiyonel ama Önerilen)

```bash
# Windows
python -m venv weather_env
weather_env\Scripts\activate

# macOS/Linux  
python3 -m venv weather_env
source weather_env/bin/activate
```

### 4. Gerekli Kütüphaneleri Yükleme

```bash
pip install -r requirements.txt
```

Eğer hata alırsanız:
```bash
pip install --upgrade pip
pip install requests
```

### 5. OpenWeatherMap API Anahtarı Alma

1. [OpenWeatherMap](https://openweathermap.org/api) sitesine gidin
2. "Sign Up" ile ücretsiz hesap oluşturun
3. Email adresinizi doğrulayın
4. Giriş yapın ve "API keys" bölümüne gidin
5. API anahtarınızı kopyalayın

**Not**: API anahtarının aktif olması 10-15 dakika sürebilir.

### 6. Uygulamayı Çalıştırma

```bash
python weather_app.py
```

### 7. API Anahtarını Yapılandırma

1. Uygulama açıldığında **Dosya > API Ayarları** menüsüne gidin
2. Aldığınız API anahtarını yapıştırın
3. **Kaydet** butonuna tıklayın
4. Uygulama artık kullanıma hazır!

## 🔍 Sorun Giderme

### Yaygın Hatalar ve Çözümleri

#### "ModuleNotFoundError: No module named 'requests'"
```bash
pip install requests
```

#### "API key is invalid"
- API anahtarınızı kontrol edin
- OpenWeatherMap hesabınızın aktif olduğundan emin olun
- 10-15 dakika bekleyip tekrar deneyin

#### "Connection Error"
- İnternet bağlantınızı kontrol edin
- Firewall ayarlarınızı kontrol edin
- VPN kullanıyorsanız kapatmayı deneyin

#### Uygulama açılmıyor
```bash
# Python sürümünü kontrol edin
python --version

# Tkinter yüklü mü kontrol edin
python -c "import tkinter; print('Tkinter OK')"
```

#### Linux'ta Tkinter hatası
```bash
# Ubuntu/Debian
sudo apt install python3-tk

# CentOS/RHEL
sudo yum install tkinter
```

### 8. İlk Kullanım İpuçları

1. **Test için İstanbul yazın** - Türkiye'den bir şehir ile test edin
2. **📍 Konumum** butonunu deneyin - Otomatik konum tespiti
3. **Tema değiştirme** - Görünüm menüsünden koyu/açık tema
4. **Favoriler** - Sık kullandığınız şehirleri kaydedin
5. **Harita özellikleri** - Google Maps, Radar, Uydu görüntüleri

## 🛠️ Gelişmiş Yapılandırma

### Yapılandırma Dosyaları

Uygulama otomatik olarak şu dosyaları oluşturur:

#### `config.json` - API Ayarları
```json
{
  "api_key": "your_openweathermap_api_key_here"
}
```

#### `settings.json` - Kullanıcı Tercihleri
```json
{
  "theme": "light",
  "auto_location": false
}
```

#### `favorites.json` - Favori Şehirler
```json
[
  "Istanbul",
  "Ankara",
  "Izmir"
]
```

### Manuel Yapılandırma

Eğer dosyaları manuel olarak düzenlemek istiyorsanız:

1. Uygulamayı kapatın
2. Yukarıdaki formatları kullanarak dosyaları oluşturun/düzenleyin
3. Uygulamayı yeniden başlatın

## 🐳 Docker ile Çalıştırma (Gelişmiş)

```dockerfile
# Dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# X11 forwarding için gerekli
ENV DISPLAY=:0

CMD ["python", "weather_app.py"]
```

```bash
# Docker build
docker build -t weather-app .

# Docker run (Linux)
docker run -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix weather-app
```

## 📱 Executable Oluşturma

### PyInstaller ile

```bash
# PyInstaller kurulumu
pip install pyinstaller

# Tek dosya olarak
pyinstaller --onefile --windowed weather_app.py

# Klasör olarak (daha hızlı başlatma)
pyinstaller --windowed weather_app.py
```

Oluşturulan dosya `dist/` klasöründe olacak.

## 🔒 Güvenlik

### API Anahtarı Güvenliği
- API anahtarınızı paylaşmayın
- Genel depolarda (GitHub) config.json dosyasını paylaşmayın
- Düzenli olarak API anahtarınızı yenileyin

### Ağ Güvenliği
- Uygulama sadece HTTPS bağlantıları kullanır
- Konum tespiti için ip-api.com servisi kullanılır
- Veriler yerel olarak saklanır

## 📊 Performans Optimizasyonu

### Hızlı Başlatma
- Sanal ortam kullanın
- Gereksiz uygulamaları kapatın
- SSD disk kullanın

### Bellek Kullanımı
- Otomatik güncellemeyi ihtiyacınıza göre ayarlayın
- Çok fazla şehri favorilere eklemeyin

## 🌐 Çoklu Dil Desteği

Şu anda uygulama Türkçe destekliyor. Başka diller eklemek için:

1. `weather_app.py` dosyasında `lang` parametresini değiştirin
2. Desteklenen diller: `en`, `tr`, `de`, `fr`, `es`, `it`, vb.

```python
params = {
    'q': city,
    'appid': self.API_KEY,
    'units': 'metric',
    'lang': 'en'  # İngilizce için
}
```

## 🔄 Güncelleme

### Otomatik Güncelleme Kontrolü
```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

### Veri Yedekleme
Ayarlarınızı yedeklemek için:
```bash
cp config.json config_backup.json
cp settings.json settings_backup.json  
cp favorites.json favorites_backup.json
```

## 📞 Destek

### Hata Bildirimi
1. [GitHub Issues](https://github.com/yourusername/weather-app/issues) sayfasına gidin
2. "New Issue" tıklayın
3. Hatayı detaylı açıklayın
4. Sistem bilgilerinizi ekleyin

### Özellik İsteği
- GitHub Issues'da "Feature Request" etiketi kullanın
- Özelliği detaylı açıklayın
- Neden gerekli olduğunu belirtin

### İletişim
- **GitHub**: [Mefe01](https://github.com/Mefe01)
- **Email**: mefekutlu98@gmail.com

## ✅ Kurulum Kontrol Listesi

- [ ] Python 3.7+ kurulu
- [ ] Proje indirildi
- [ ] Sanal ortam oluşturuldu (opsiyonel)
- [ ] requirements.txt yüklendi
- [ ] OpenWeatherMap hesabı oluşturuldu
- [ ] API anahtarı alındı
- [ ] Uygulama başlatıldı
- [ ] API anahtarı uygulamaya girildi
- [ ] Test şehri arandı
- [ ] Hava durumu başarıyla gösterildi

🎉 **Tebrikler! Uygulamanız kullanıma hazır.**

---

Bu kılavuzda sorunuz varsa lütfen GitHub Issues sayfasında belirtin.