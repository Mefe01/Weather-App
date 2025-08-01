import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json
from datetime import datetime, timedelta
import threading
import webbrowser
import os


class HavaDurumuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌤️ Hava Durumu Uygulaması v2.0")
        self.root.geometry("700x900")
        self.root.resizable(True, True)

        # API anahtarları
        self.API_KEY = self.load_api_key()
        self.BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
        self.FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

        # Ayarları yükle
        self.settings = self.load_settings()
        self.current_theme = self.settings.get('theme', 'light')

        # Stil ayarları
        self.setup_theme()

        # Uygulama verileri
        self.favorites = self.load_favorites()
        self.auto_update = False
        self.current_city = ""
        self.current_coords = None

        self.setup_ui()
        self.create_menu()

        # Tema uygula
        self.apply_theme()

    def load_api_key(self):
        """API anahtarını config dosyasından yükle"""
        try:
            if os.path.exists('config.json'):
                with open('config.json', 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    return config.get('api_key', '')
        except:
            pass
        return ''

    def save_api_key(self, api_key):
        """API anahtarını config dosyasına kaydet"""
        try:
            config = {'api_key': api_key}
            if os.path.exists('config.json'):
                with open('config.json', 'r', encoding='utf-8') as f:
                    config.update(json.load(f))

            config['api_key'] = api_key
            with open('config.json', 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
        except:
            pass

    def load_settings(self):
        """Ayarları yükle"""
        try:
            if os.path.exists('settings.json'):
                with open('settings.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return {'theme': 'light', 'auto_location': False}

    def save_settings(self):
        """Ayarları kaydet"""
        try:
            with open('settings.json', 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, ensure_ascii=False, indent=2)
        except:
            pass

    def setup_theme(self):
        """Tema ayarlarını hazırla"""
        self.themes = {
            'light': {
                'bg': '#ffffff',
                'fg': '#000000',
                'select_bg': '#0078d4',
                'select_fg': '#ffffff',
                'entry_bg': '#ffffff',
                'entry_fg': '#000000',
                'button_bg': '#f0f0f0',
                'frame_bg': '#f8f9fa'
            },
            'dark': {
                'bg': '#2b2b2b',
                'fg': '#ffffff',
                'select_bg': '#404040',
                'select_fg': '#ffffff',
                'entry_bg': '#404040',
                'entry_fg': '#ffffff',
                'button_bg': '#404040',
                'frame_bg': '#353535'
            }
        }

        # TTK Style
        self.style = ttk.Style()
        self.style.theme_use('clam')

    def apply_theme(self):
        """Temayı uygula"""
        theme = self.themes[self.current_theme]

        # Ana pencere
        self.root.configure(bg=theme['bg'])

        # TTK stilleri
        self.style.configure('TLabel',
                             background=theme['bg'],
                             foreground=theme['fg'])

        self.style.configure('TFrame',
                             background=theme['bg'])

        self.style.configure('TLabelFrame',
                             background=theme['bg'],
                             foreground=theme['fg'])

        self.style.configure('TButton',
                             background=theme['button_bg'],
                             foreground=theme['fg'])

        self.style.configure('TEntry',
                             fieldbackground=theme['entry_bg'],
                             foreground=theme['entry_fg'])

        self.style.map('TButton',
                       background=[('active', theme['select_bg'])])

    def toggle_theme(self):
        """Tema değiştir"""
        self.current_theme = 'dark' if self.current_theme == 'light' else 'light'
        self.settings['theme'] = self.current_theme
        self.save_settings()
        self.apply_theme()

        theme_name = "Koyu" if self.current_theme == 'dark' else "Açık"
        self.status_var.set(f"{theme_name} tema aktif")

    def get_current_location(self):
        """Mevcut konumu tespit et"""
        self.status_var.set("Konum tespit ediliyor...")
        self.root.update()

        thread = threading.Thread(target=self._fetch_location)
        thread.daemon = True
        thread.start()

    def _fetch_location(self):
        """Konumu arka planda tespit et"""
        try:
            # IP bazlı konum tespiti
            response = requests.get('http://ip-api.com/json/', timeout=10)

            if response.status_code == 200:
                data = response.json()
                if data['status'] == 'success':
                    city = data['city']
                    country = data['country']

                    # UI'yi güncelle
                    self.root.after(0, self._update_location_ui, city, country)
                else:
                    self.root.after(0, lambda: messagebox.showerror("Hata", "Konum tespit edilemedi!"))
            else:
                self.root.after(0, lambda: messagebox.showerror("Hata", "Konum servisi yanıt vermiyor!"))

        except requests.exceptions.ConnectionError:
            self.root.after(0, lambda: messagebox.showerror("Hata", "İnternet bağlantısını kontrol edin!"))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Hata", f"Konum tespit hatası:\n{str(e)}"))
        finally:
            self.root.after(0, lambda: self.status_var.set("Hazır"))

    def _update_location_ui(self, city, country):
        """Tespit edilen konumu UI'ya yaz"""
        location_text = f"{city}, {country}"
        self.city_entry.delete(0, tk.END)
        self.city_entry.insert(0, city)

        # Otomatik arama yap
        if messagebox.askyesno("Konum Tespit Edildi",
                               f"Konumunuz: {location_text}\n\nHava durumunu getirmek istiyor musunuz?"):
            self.get_weather()

    def show_api_settings(self):
        """API ayarları penceresini göster"""
        api_window = tk.Toplevel(self.root)
        api_window.title("API Anahtarı Ayarları")
        api_window.geometry("500x300")
        api_window.resizable(False, False)
        api_window.transient(self.root)
        api_window.grab_set()

        # Tema uygula
        theme = self.themes[self.current_theme]
        api_window.configure(bg=theme['bg'])

        frame = ttk.Frame(api_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)

        # Başlık
        title_label = ttk.Label(frame, text="🔑 API Anahtarı Ayarları",
                                font=("Arial", 14, "bold"))
        title_label.pack(pady=(0, 20))

        # Açıklama
        info_text = """OpenWeatherMap API anahtarına ihtiyacınız var:

1. https://openweathermap.org/api adresine gidin
2. Ücretsiz hesap oluşturun  
3. API anahtarınızı alın
4. Aşağıdaki alana yapıştırın"""

        info_label = ttk.Label(frame, text=info_text, font=("Arial", 10))
        info_label.pack(pady=(0, 20))

        # API key girişi
        ttk.Label(frame, text="API Anahtarı:", font=("Arial", 12)).pack(anchor=tk.W)

        api_entry = ttk.Entry(frame, font=("Arial", 11), width=50, show="*")
        api_entry.pack(fill=tk.X, pady=(5, 20))
        api_entry.insert(0, self.API_KEY)

        # Butonlar
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X)

        def save_and_close():
            new_key = api_entry.get().strip()
            if new_key:
                self.API_KEY = new_key
                self.save_api_key(new_key)
                messagebox.showinfo("Başarılı", "API anahtarı kaydedildi!")
                api_window.destroy()
            else:
                messagebox.showwarning("Uyarı", "Lütfen geçerli bir API anahtarı girin!")

        ttk.Button(button_frame, text="💾 Kaydet", command=save_and_close).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="❌ İptal", command=api_window.destroy).pack(side=tk.LEFT)

        # Web sitesini aç butonu
        ttk.Button(button_frame, text="🌐 OpenWeatherMap'i Aç",
                   command=lambda: webbrowser.open("https://openweathermap.org/api")).pack(side=tk.RIGHT)

    def create_menu(self):
        """Menü çubuğu oluştur"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # Dosya menüsü
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Dosya", menu=file_menu)
        file_menu.add_command(label="🔑 API Ayarları", command=self.show_api_settings)
        file_menu.add_separator()
        file_menu.add_command(label="❌ Çıkış", command=self.root.quit)

        # Konum menüsü
        location_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Konum", menu=location_menu)
        location_menu.add_command(label="📍 Mevcut Konumu Tespit Et", command=self.get_current_location)
        location_menu.add_separator()
        location_menu.add_command(label="🗺️ Haritada Göster", command=self.show_on_map)
        location_menu.add_command(label="🌧️ Radar Haritası", command=self.show_weather_radar)
        location_menu.add_command(label="🛰️ Uydu Görüntüsü", command=self.show_satellite_view)

        # Görünüm menüsü
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Görünüm", menu=view_menu)
        theme_text = "🌙 Koyu Tema" if self.current_theme == 'light' else "☀️ Açık Tema"
        view_menu.add_command(label=theme_text, command=self.toggle_theme)
        view_menu.add_separator()
        view_menu.add_command(label="🔄 Otomatik Güncelleme", command=self.toggle_auto_update)

        # Favoriler menüsü
        self.favorites_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Favoriler", menu=self.favorites_menu)
        self.update_favorites_menu()

        # Yardım menüsü
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Yardım", menu=help_menu)
        help_menu.add_command(label="📖 Kullanım Kılavuzu", command=self.show_help)
        help_menu.add_command(label="🐛 GitHub'da Görüntüle",
                              command=lambda: webbrowser.open("https://github.com/yourusername/weather-app"))
        help_menu.add_separator()
        help_menu.add_command(label="ℹ️ Hakkında", command=self.show_about)

    def show_help(self):
        """Yardım penceresini göster"""
        help_text = """🌤️ Hava Durumu Uygulaması - Kullanım Kılavuzu

🔧 İlk Kurulum:
• Dosya > API Ayarları menüsünden OpenWeatherMap API anahtarınızı girin

📍 Konum İşlemleri:
• Konum > Mevcut Konumu Tespit Et - Otomatik konum bulma
• Şehir adını manuel olarak yazabilirsiniz

🗺️ Harita Özellikleri:
• Google Maps, Radar ve Uydu görüntüleri
• Koordinat ve zaman dilimi bilgileri

⭐ Favoriler:
• Sık kullandığınız şehirleri kaydedin
• Favoriler menüsünden hızlı erişim

🎨 Tema:
• Açık/Koyu tema seçenekleri
• Görünüm menüsünden değiştirin

🔄 Otomatik Güncelleme:
• Her 10 dakikada bir veri yenileme
• Görünüm menüsünden aktifleştirin

⌨️ Kısayollar:
• Enter - Hava durumu ara
• Şehir adını yazıp Enter'a basın"""

        messagebox.showinfo("Kullanım Kılavuzu", help_text)

    def show_about(self):
        """Hakkında penceresini göster"""
        about_text = """🌤️ Hava Durumu Uygulaması v2.0

👨‍💻 Geliştirici: Mehmet Efe KUTLU
🐍 Dil: Python 3.12
🔧 Framework: Tkinter

📦 Özellikler:
• Gerçek zamanlı hava durumu
• 5 günlük tahmin
• Konum tespiti
• Harita entegrasyonu
• Tema desteği
• Favori şehirler

🌐 Veri Kaynağı: OpenWeatherMap API
📱 Platform: Windows, macOS, Linux

💙 Açık kaynak projesi
🐛 Hata bildirimi: GitHub Issues"""

        messagebox.showinfo("Hakkında", about_text)

    def setup_ui(self):
        # Ana frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # Başlık
        title_label = ttk.Label(main_frame, text="🌤️ Hava Durumu Uygulaması",
                                font=("Arial", 18, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Şehir girişi ve butonlar
        input_frame = ttk.Frame(main_frame)
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(1, weight=1)

        ttk.Label(input_frame, text="Şehir:", font=("Arial", 12)).grid(
            row=0, column=0, sticky=tk.W, padx=(0, 10))

        self.city_entry = ttk.Entry(input_frame, font=("Arial", 12))
        self.city_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        self.city_entry.bind('<Return>', lambda event: self.get_weather())

        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=0, column=2)

        location_btn = ttk.Button(button_frame, text="📍 Konumum",
                                  command=self.get_current_location)
        location_btn.grid(row=0, column=0, padx=(0, 5))

        search_btn = ttk.Button(button_frame, text="🔍 Ara", command=self.get_weather)
        search_btn.grid(row=0, column=1, padx=(0, 5))

        self.fav_btn = ttk.Button(button_frame, text="⭐ Favoriye Ekle",
                                  command=self.add_to_favorites, state='disabled')
        self.fav_btn.grid(row=0, column=2)

        # Mevcut hava durumu
        self.current_frame = ttk.LabelFrame(main_frame, text="📍 Güncel Hava Durumu",
                                            padding="15")
        self.current_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E),
                                pady=(0, 10))
        self.current_frame.columnconfigure(0, weight=1)

        self.setup_current_weather_ui()

        # Harita bölümü
        self.map_frame = ttk.LabelFrame(main_frame, text="🗺️ Konum & Harita",
                                        padding="15")
        self.map_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E),
                            pady=(0, 10))
        self.map_frame.columnconfigure(0, weight=1)

        self.setup_map_ui()

        # 5 günlük tahmin
        self.forecast_frame = ttk.LabelFrame(main_frame, text="📅 5 Günlük Tahmin",
                                             padding="15")
        self.forecast_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E),
                                 pady=(0, 10))
        self.forecast_frame.columnconfigure(0, weight=1)

        self.setup_forecast_ui()

        # Durum çubuğu
        self.status_var = tk.StringVar()
        theme_text = "Koyu" if self.current_theme == 'dark' else "Açık"
        self.status_var.set(f"Hazır - {theme_text} tema aktif")

        status_bar = ttk.Label(main_frame, textvariable=self.status_var,
                               relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))

        # Başlangıçta gizle
        self.current_frame.grid_remove()
        self.map_frame.grid_remove()
        self.forecast_frame.grid_remove()

    def setup_current_weather_ui(self):
        """Güncel hava durumu UI bileşenleri"""
        self.city_label = ttk.Label(self.current_frame, text="",
                                    font=("Arial", 14, "bold"))
        self.city_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))

        self.temp_label = ttk.Label(self.current_frame, text="",
                                    font=("Arial", 24, "bold"))
        self.temp_label.grid(row=1, column=0, columnspan=2, pady=(0, 10))

        self.desc_label = ttk.Label(self.current_frame, text="",
                                    font=("Arial", 12))
        self.desc_label.grid(row=2, column=0, columnspan=2, pady=(0, 15))

        # Detay bilgileri için frame
        details_frame = ttk.Frame(self.current_frame)
        details_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E))
        details_frame.columnconfigure(0, weight=1)
        details_frame.columnconfigure(1, weight=1)

        # Sol kolon
        left_frame = ttk.Frame(details_frame)
        left_frame.grid(row=0, column=0, sticky=(tk.W, tk.N))

        self.feels_like_label = ttk.Label(left_frame, text="")
        self.feels_like_label.grid(row=0, column=0, sticky=tk.W, pady=2)

        self.humidity_label = ttk.Label(left_frame, text="")
        self.humidity_label.grid(row=1, column=0, sticky=tk.W, pady=2)

        self.pressure_label = ttk.Label(left_frame, text="")
        self.pressure_label.grid(row=2, column=0, sticky=tk.W, pady=2)

        # Sağ kolon
        right_frame = ttk.Frame(details_frame)
        right_frame.grid(row=0, column=1, sticky=(tk.W, tk.N))

        self.wind_label = ttk.Label(right_frame, text="")
        self.wind_label.grid(row=0, column=0, sticky=tk.W, pady=2)

        self.visibility_label = ttk.Label(right_frame, text="")
        self.visibility_label.grid(row=1, column=0, sticky=tk.W, pady=2)

        self.update_time_label = ttk.Label(right_frame, text="")
        self.update_time_label.grid(row=2, column=0, sticky=tk.W, pady=2)

    def setup_map_ui(self):
        """Harita bölümü UI bileşenleri"""
        # Konum bilgileri
        location_frame = ttk.Frame(self.map_frame)
        location_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        location_frame.columnconfigure(0, weight=1)

        self.coords_label = ttk.Label(location_frame, text="", font=("Arial", 10))
        self.coords_label.grid(row=0, column=0, sticky=tk.W)

        self.timezone_label = ttk.Label(location_frame, text="", font=("Arial", 10))
        self.timezone_label.grid(row=1, column=0, sticky=tk.W)

        self.sunrise_sunset_label = ttk.Label(location_frame, text="", font=("Arial", 10))
        self.sunrise_sunset_label.grid(row=2, column=0, sticky=tk.W)

        # Harita butonları
        map_buttons_frame = ttk.Frame(self.map_frame)
        map_buttons_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(10, 0))

        map_btn = ttk.Button(map_buttons_frame, text="🗺️ Google Maps",
                             command=self.show_on_map)
        map_btn.grid(row=0, column=0, padx=(0, 10))

        radar_btn = ttk.Button(map_buttons_frame, text="🌧️ Radar",
                               command=self.show_weather_radar)
        radar_btn.grid(row=0, column=1, padx=(0, 10))

        satellite_btn = ttk.Button(map_buttons_frame, text="🛰️ Uydu",
                                   command=self.show_satellite_view)
        satellite_btn.grid(row=0, column=2)

    def setup_forecast_ui(self):
        """5 günlük tahmin UI bileşenleri"""
        # Tahmin kartları için canvas ve scrollbar
        canvas = tk.Canvas(self.forecast_frame, height=150)
        scrollbar = ttk.Scrollbar(self.forecast_frame, orient="horizontal", command=canvas.xview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(xscrollcommand=scrollbar.set)

        canvas.grid(row=0, column=0, sticky=(tk.W, tk.E))
        scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))

        self.forecast_cards_frame = scrollable_frame

    def get_weather(self):
        """Hava durumu verilerini al"""
        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning("Uyarı", "Lütfen bir şehir adı girin!")
            return

        if not self.API_KEY:
            messagebox.showerror("API Anahtarı Gerekli",
                                 "Lütfen önce API anahtarınızı ayarlayın!\n\n"
                                 "Dosya > API Ayarları menüsünden ayarlayabilirsiniz.")
            self.show_api_settings()
            return

        self.status_var.set("Veriler alınıyor...")
        self.root.update()

        # Thread'de çalıştır ki UI donmasın
        thread = threading.Thread(target=self._fetch_weather_data, args=(city,))
        thread.daemon = True
        thread.start()

    def _fetch_weather_data(self, city):
        """Hava durumu verilerini arka planda al"""
        try:
            # Mevcut hava durumu
            params = {
                'q': city,
                'appid': self.API_KEY,
                'units': 'metric',
                'lang': 'tr'
            }

            current_response = requests.get(self.BASE_URL, params=params, timeout=10)

            if current_response.status_code == 200:
                current_data = current_response.json()

                # 5 günlük tahmin
                forecast_response = requests.get(self.FORECAST_URL, params=params, timeout=10)
                forecast_data = forecast_response.json() if forecast_response.status_code == 200 else None

                # UI'yi main thread'de güncelle
                self.root.after(0, self._update_ui, current_data, forecast_data, city)
            else:
                error_msg = {
                    404: f"'{city}' şehri bulunamadı!",
                    401: "API anahtarı geçersiz! Lütfen kontrol edin.",
                }.get(current_response.status_code,
                      f"Veri alınamadı! Hata kodu: {current_response.status_code}")

                self.root.after(0, lambda: messagebox.showerror("Hata", error_msg))
                self.root.after(0, lambda: self.status_var.set("Hata oluştu"))

        except requests.exceptions.Timeout:
            self.root.after(0, lambda: messagebox.showerror("Hata", "Bağlantı zaman aşımına uğradı!"))
        except requests.exceptions.ConnectionError:
            self.root.after(0, lambda: messagebox.showerror("Hata", "İnternet bağlantısını kontrol edin!"))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Hata", f"Beklenmeyen hata:\n{str(e)}"))
        finally:
            self.root.after(0, self._update_status_ready)

    def _update_status_ready(self):
        """Durum çubuğunu hazır duruma getir"""
        theme_text = "Koyu" if self.current_theme == 'dark' else "Açık"
        self.status_var.set(f"Hazır - {theme_text} tema aktif")

    def _update_ui(self, current_data, forecast_data, city):
        """UI'yi güncelle"""
        self.current_city = city
        self.current_coords = (current_data['coord']['lat'], current_data['coord']['lon'])

        self.display_current_weather(current_data)
        self.display_location_info(current_data)

        if forecast_data:
            self.display_forecast(forecast_data)

        self.fav_btn.config(state='normal')
        self.status_var.set(f"Son güncelleme: {datetime.now().strftime('%H:%M:%S')}")

    def display_current_weather(self, data):
        """Güncel hava durumunu göster"""
        # Şehir adı ve ülke
        city_name = data['name']
        country = data['sys']['country']
        self.city_label.config(text=f"📍 {city_name}, {country}")

        # Sıcaklık
        temp = round(data['main']['temp'])
        self.temp_label.config(text=f"{temp}°C")

        # Hava durumu açıklaması
        description = data['weather'][0]['description'].title()
        weather_icon = self.get_weather_icon(data['weather'][0]['main'])
        self.desc_label.config(text=f"{weather_icon} {description}")

        # Detay bilgileri
        feels_like = round(data['main']['feels_like'])
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        wind_speed = data['wind']['speed']
        visibility = data.get('visibility', 0) / 1000

        self.feels_like_label.config(text=f"🌡️ Hissedilen: {feels_like}°C")
        self.humidity_label.config(text=f"💧 Nem: %{humidity}")
        self.pressure_label.config(text=f"📊 Basınç: {pressure} hPa")
        self.wind_label.config(text=f"💨 Rüzgar: {wind_speed} m/s")
        self.visibility_label.config(text=f"👁️ Görüş: {visibility:.1f} km")

        now = datetime.now().strftime("%H:%M")
        self.update_time_label.config(text=f"🕐 Güncelleme: {now}")

        # Frame'leri göster
        self.current_frame.grid()
        self.map_frame.grid()
        self.forecast_frame.grid()

    def display_location_info(self, data):
        """Konum bilgilerini göster"""
        lat = data['coord']['lat']
        lon = data['coord']['lon']

        # Koordinatlar
        self.coords_label.config(text=f"🧭 Koordinatlar: {lat:.4f}, {lon:.4f}")

        # Zaman dilimi
        timezone_offset = data['timezone'] / 3600  # saniyeden saate çevir
        tz_sign = "+" if timezone_offset >= 0 else ""
        self.timezone_label.config(text=f"🕐 Zaman Dilimi: UTC{tz_sign}{timezone_offset:.0f}")

        # Gün doğumu ve batımı
        sunrise = datetime.fromtimestamp(data['sys']['sunrise']).strftime("%H:%M")
        sunset = datetime.fromtimestamp(data['sys']['sunset']).strftime("%H:%M")
        self.sunrise_sunset_label.config(text=f"🌅 Gün doğumu: {sunrise} | 🌇 Gün batımı: {sunset}")

    def display_forecast(self, data):
        """5 günlük tahmini göster"""
        # Önceki kartları temizle
        for widget in self.forecast_cards_frame.winfo_children():
            widget.destroy()

        # Günlük verileri grupla
        daily_data = {}
        for item in data['list']:
            date = datetime.fromtimestamp(item['dt']).date()
            if date not in daily_data:
                daily_data[date] = []
            daily_data[date].append(item)

        # İlk 5 günü al
        dates = sorted(daily_data.keys())[:5]

        for i, date in enumerate(dates):
            day_data = daily_data[date]

            # Günün ortalamasını hesapla
            temps = [item['main']['temp'] for item in day_data]
            avg_temp = round(sum(temps) / len(temps))
            min_temp = round(min(temps))
            max_temp = round(max(temps))

            # En yaygın hava durumu
            weather_conditions = [item['weather'][0]['main'] for item in day_data]
            main_weather = max(set(weather_conditions), key=weather_conditions.count)

            # Kart oluştur
            card = ttk.Frame(self.forecast_cards_frame, padding="10", relief="ridge")
            card.grid(row=0, column=i, padx=5, pady=5, sticky=(tk.N, tk.S))

            # Gün adı
            if date == datetime.now().date():
                day_name = "Bugün"
            elif date == datetime.now().date() + timedelta(days=1):
                day_name = "Yarın"
            else:
                day_name = date.strftime("%A")[:3]

            day_label = ttk.Label(card, text=day_name, font=("Arial", 10, "bold"))
            day_label.grid(row=0, column=0, pady=(0, 5))

            # Tarih
            date_label = ttk.Label(card, text=date.strftime("%d/%m"), font=("Arial", 9))
            date_label.grid(row=1, column=0, pady=(0, 5))

            # İkon
            icon = self.get_weather_icon(main_weather)
            icon_label = ttk.Label(card, text=icon, font=("Arial", 20))
            icon_label.grid(row=2, column=0, pady=(0, 5))

            # Sıcaklık
            temp_label = ttk.Label(card, text=f"{avg_temp}°C", font=("Arial", 12, "bold"))
            temp_label.grid(row=3, column=0)

            # Min/Max sıcaklık
            minmax_label = ttk.Label(card, text=f"{max_temp}°/{min_temp}°",
                                     font=("Arial", 9), foreground="gray")
            minmax_label.grid(row=4, column=0)

    def show_on_map(self):
        """Şehri Google Maps'te göster"""
        if not self.current_coords:
            messagebox.showwarning("Uyarı", "Önce bir şehir arayın!")
            return

        lat, lon = self.current_coords
        url = f"https://www.google.com/maps/@{lat},{lon},12z"
        webbrowser.open(url)
        self.status_var.set("Google Maps açıldı")

    def show_weather_radar(self):
        """Hava durumu radarını göster"""
        if not self.current_coords:
            messagebox.showwarning("Uyarı", "Önce bir şehir arayın!")
            return

        lat, lon = self.current_coords
        # OpenWeatherMap'in radar haritası
        url = f"https://openweathermap.org/weathermap?basemap=map&cities=false&layer=radar&lat={lat}&lon={lon}&zoom=8"
        webbrowser.open(url)
        self.status_var.set("Hava radar haritası açıldı")

    def show_satellite_view(self):
        """Uydu görüntüsünü göster"""
        if not self.current_coords:
            messagebox.showwarning("Uyarı", "Önce bir şehir arayın!")
            return

        lat, lon = self.current_coords
        # Google Maps uydu görünümü
        url = f"https://www.google.com/maps/@{lat},{lon},12z/data=!3m1!1e3"
        webbrowser.open(url)
        self.status_var.set("Uydu görüntüsü açıldı")

    def add_to_favorites(self):
        """Şehri favorilere ekle"""
        if self.current_city and self.current_city not in self.favorites:
            self.favorites.append(self.current_city)
            self.save_favorites()
            self.update_favorites_menu()
            messagebox.showinfo("Başarılı", f"{self.current_city} favorilere eklendi!")
        elif self.current_city in self.favorites:
            messagebox.showinfo("Bilgi", "Bu şehir zaten favorilerinizde!")

    def load_from_favorite(self, city):
        """Favorilerden şehir yükle"""
        self.city_entry.delete(0, tk.END)
        self.city_entry.insert(0, city)
        self.get_weather()

    def remove_from_favorites(self, city):
        """Favorilerden şehir çıkar"""
        if city in self.favorites:
            self.favorites.remove(city)
            self.save_favorites()
            self.update_favorites_menu()
            messagebox.showinfo("Başarılı", f"{city} favorilerden çıkarıldı!")

    def update_favorites_menu(self):
        """Favoriler menüsünü güncelle"""
        self.favorites_menu.delete(0, tk.END)

        if self.favorites:
            for city in self.favorites:
                city_menu = tk.Menu(self.favorites_menu, tearoff=0)
                city_menu.add_command(label="Hava Durumunu Göster",
                                      command=lambda c=city: self.load_from_favorite(c))
                city_menu.add_command(label="Favorilerden Çıkar",
                                      command=lambda c=city: self.remove_from_favorites(c))
                self.favorites_menu.add_cascade(label=city, menu=city_menu)
        else:
            self.favorites_menu.add_command(label="Favori şehir yok", state='disabled')

    def load_favorites(self):
        """Favorileri dosyadan yükle"""
        try:
            with open('favorites.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []

    def save_favorites(self):
        """Favorileri dosyaya kaydet"""
        try:
            with open('favorites.json', 'w', encoding='utf-8') as f:
                json.dump(self.favorites, f, ensure_ascii=False, indent=2)
        except:
            pass

    def toggle_auto_update(self):
        """Otomatik güncellemeyi aç/kapat"""
        self.auto_update = not self.auto_update
        if self.auto_update and self.current_city:
            self.start_auto_update()
            messagebox.showinfo("Bilgi", "Otomatik güncelleme açıldı! (Her 10 dakikada bir)")
        else:
            messagebox.showinfo("Bilgi", "Otomatik güncelleme kapatıldı!")

    def start_auto_update(self):
        """Otomatik güncellemeyi başlat"""
        if self.auto_update and self.current_city:
            thread = threading.Thread(target=self._fetch_weather_data, args=(self.current_city,))
            thread.daemon = True
            thread.start()

            # 10 dakika sonra tekrar çalıştır
            self.root.after(600000, self.start_auto_update)  # 600000 ms = 10 dakika

    def get_weather_icon(self, weather_main):
        """Hava durumuna göre emoji döndür"""
        icons = {
            'Clear': '☀️',
            'Clouds': '☁️',
            'Rain': '🌧️',
            'Drizzle': '🌦️',
            'Thunderstorm': '⛈️',
            'Snow': '❄️',
            'Mist': '🌫️',
            'Fog': '🌫️',
            'Haze': '🌫️'
        }
        return icons.get(weather_main, '🌤️')


if __name__ == "__main__":
    root = tk.Tk()
    app = HavaDurumuApp(root)
    root.mainloop()