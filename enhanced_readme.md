# Gelişmiş VFS Global Bot v10.0

Bu bot, VFS Global vize randevu sistemi için geliştirilmiş tam otomatik rezervasyon botudur. $300 seviyesindeki profesyonel özelliklerin tamamını içerir.

## 🚀 Yeni Eklenen Özellikler

### Temel Özellikler (Mevcut)
- Anti-detection Edge WebDriver
- CAPTCHA otomatik çözümü (CapSolver)
- SMS doğrulama sistemi
- Otomatik form doldurma
- Gelişmiş bot algılama koruması

### Yeni Gelişmiş Özellikler ($300 Seviyesi)

#### 🔄 Proxy Yönetimi
- Çoklu proxy desteği
- Otomatik proxy rotasyonu
- Başarısız proxy tespit ve atlama
- IP değiştirme koruması

#### 🔍 Sürekli Randevu Tarama
- Arka planda sürekli tarama
- Çoklu thread desteği
- Akıllı tarama aralıkları
- Randevu bulunduğunda anında bildirim

#### 📊 Veritabanı Sistemi
- SQLite veritabanı entegrasyonu
- Session kayıtları
- Randevu geçmişi
- Detaylı log sistemi

#### 🔔 Bildirim Sistemleri
- Telegram bot bildirimi
- Discord webhook desteği
- Randevu bulunduğunda anında uyarı
- Durum raporları

#### 💾 Session Yönetimi
- Otomatik session kaydetme
- Session geri yükleme
- Çoklu sekme session desteği
- Timeout koruması

#### 🎯 Otomatik Rezervasyon
- Bulunan randevuları otomatik alma
- Akıllı tarih ve saat seçimi
- Tercih edilene göre önceliklendirme
- Başarılı rezervasyon bildirimi

#### 📅 Gelişmiş Tarih Seçimi
- Tercih edilen tarih listesi
- Esnek tarih aralığı
- En uygun slot seçimi
- Sabah saatleri önceliği

#### ⚡ Rate Limiting Koruması
- İstek hızı kontrolü
- Otomatik bekleme sistemi
- IP ban koruması
- Güvenli istek aralıkları

## 📋 Sistem Gereksinimleri

- Python 3.8 veya üzeri
- Windows/macOS/Linux
- Microsoft Edge tarayıcısı
- İnternet bağlantısı (stabil)
- Minimum 4GB RAM

## 🛠 Kurulum

### Adım 1: Dosyaları İndirin
Tüm bot dosyalarını aynı klasöre yerleştirin.

### Adım 2: Otomatik Kurulum
```bash
python install.py
```

### Adım 3: Konfigürasyon
`user_config.py` dosyasını düzenleyin:

```python
# Zorunlu ayarlar
EMAIL = "email@example.com"
PASSWORD = "your-password"
PHONE_NUMBER = "+90XXXXXXXXXX"
CAPSOLVER_API_KEY = "your-api-key"

# SMS ayarları
SMS_USERNAME = "your-username"
SMS_PASSWORD = "your-password"

# Opsiyonel bildirim
TELEGRAM_BOT_TOKEN = "bot-token"
TELEGRAM_CHAT_ID = "chat-id"
DISCORD_WEBHOOK = "webhook-url"
```

### Adım 4: Çalıştırma
```bash
python run_enhanced.py
```

## 🔧 Gelişmiş Ayarlar

### Proxy Kullanımı
`proxies.txt` dosyasına proxy'lerinizi ekleyin:
```
127.0.0.1:8080
proxy1.example.com:3128:username:password
192.168.1.100:8080
```

### Randevu Tercihleri
```python
PREFERRED_DATES = [
    "2024-12-25",
    "2024-12-26"
]

PREFERRED_TIMES = [
    "09:00", "10:00", "11:00"
]
```

### Otomatik Rezervasyon
```python
AUTO_BOOKING_ENABLED = True  # Otomatik alma
MAX_BOOKING_ATTEMPTS = 5     # Maksimum deneme
```

## 📱 Bildirim Kurulumu

### Telegram Bot
1. @BotFather ile yeni bot oluşturun
2. API token alın
3. Chat ID'nizi öğrenin (@userinfobot)
4. Konfigürasyona ekleyin

### Discord Webhook
1. Discord sunucunuzda webhook oluşturun
2. Webhook URL'ini kopyalayın
3. Konfigürasyona ekleyin

## 🔍 Kullanım

### Temel Kullanım
```bash
python run_enhanced.py
```

### Çoklu Sekme
Bot otomatik olarak birden fazla sekme açabilir (max 5).

### Sürekli Tarama
Bot arka planda sürekli randevu tarar ve bulduğunda bildirim gönderir.

### Session Yönetimi
Bot session'ları otomatik kaydeder ve sonraki çalışmalarda geri yükler.

## 📊 İstatistikler ve Raporlama

Bot çalışırken detaylı istatistikler sunar:
- Aktif sekme sayısı
- Tarama durumu
- Veritabanı kayıtları
- Bellek kullanımı
- Başarı oranları

## ⚠️ Önemli Notlar

### Güvenlik
- Bot algılama koruması maksimum seviyede
- Proxy kullanımı önerilir
- Rate limiting aktif
- Session şifreleme

### API Limitleri
- CapSolver: Kredi bazlı sistem
- SMS Gateway: Günlük limit
- Telegram: Dakikada 30 mesaj

### Yasal Uyarı
Bu bot sadece eğitim ve test amaçlıdır. Kullanımdan doğan sorumluluk kullanıcıya aittir.

## 🐛 Sorun Giderme

### Yaygın Sorunlar

#### Bot Başlamıyor
- Python sürümünü kontrol edin (3.8+)
- Gerekli paketlerin yüklü olduğundan emin olun
- `pip install -r requirements.txt`

#### CAPTCHA Çözülmüyor
- CapSolver API anahtarını kontrol edin
- Kredinizi kontrol edin
- İnternet bağlantınızı test edin

#### SMS Gelmiyor
- SMS gateway ayarlarını kontrol edin
- Telefon numarasının doğru olduğundan emin olun
- Manuel giriş modunu deneyin

#### Proxy Çalışmıyor
- Proxy'nin aktif olduğundan emin olun
- Kimlik doğrulama bilgilerini kontrol edin
- Proxy formatını kontrol edin

### Hata Kodları
- `403 Forbidden`: Anti-bot koruması, proxy değiştirin
- `Rate Limited`: Çok hızlı istek, bekleme süresi
- `Session Expired`: Session süresi dolmuş, yeniden login

## 📈 Performans Optimizasyonu

### Önerilen Ayarlar
- Proxy kullanın
- Rate limiting'i azaltmayın
- Maksimum 3 sekme kullanın
- SSD disk kullanın

### Bellek Kullanımı
- Her sekme ~200MB RAM
- Veritabanı ~50MB
- Toplam ~1GB RAM önerilir

## 🔄 Güncelleme Geçmişi

### v10.0 (Gelişmiş Özellikler)
- Çoklu proxy desteği ve rotasyon
- Sürekli randevu tarama sistemi
- SQLite veritabanı entegrasyonu
- Telegram/Discord bildirim sistemleri
- Gelişmiş session yönetimi
- Otomatik rezervasyon özelliği
- Rate limiting koruması
- Akıllı tarih seçim algoritması
- Çoklu thread desteği
- Detaylı durum raporlama

### v9.0 (Anti-Detection)
- Maksimum seviye bot algılama koruması
- Gelişmiş stealth modları
- Fingerprinting koruması
- İnsan davranış simülasyonu

### v8.0 (Temel Özellikler)
- CAPTCHA otomatik çözümü
- SMS doğrulama sistemi
- Otomatik form doldurma
- Çoklu sekme desteği

## 🤝 Destek ve İletişim

### Hata Raporlama
Karşılaştığınız sorunları detaylı şekilde rapor edin:
- Hata mesajı
- Hangi adımda oluştu
- Sistem bilgileri
- Log dosyaları

### Özellik İstekleri
Yeni özellik önerilerinizi paylaşın:
- Ne yapmak istediğinizi açıklayın
- Neden gerekli olduğunu belirtin
- Benzer alternatifleri araştırın

## 📚 Ek Kaynaklar

### API Dokümantasyonları
- [CapSolver API](https://docs.capsolver.com/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Discord Webhooks](https://discord.com/developers/docs/resources/webhook)

### Selenium Kaynakları
- [Selenium Dokümantasyonu](https://selenium-python.readthedocs.io/)
- [Anti-Detection Teknikleri](https://github.com/ultrafunkamsterdam/undetected-chromedriver)
- [WebDriver Manager](https://github.com/SergeyPirogov/webdriver_manager)

### Proxy Sağlayıcıları
- Residential proxy'ler önerilir
- Datacenter proxy'ler daha ucuz
- Rotating proxy servisleri ideal

## 🔐 Güvenlik Önerileri

### Kimlik Bilgileri
- API anahtarlarını paylaşmayın
- Güçlü şifreler kullanın
- İki faktörlü kimlik doğrulamayı aktifleştirin

### Proxy Güvenliği
- Güvenilir proxy sağlayıcıları kullanın
- Free proxy'lerden kaçının
- HTTPS proxy'leri tercih edin

### Bot Güvenliği
- Rate limiting ayarlarını değiştirmeyin
- Çok fazla sekme açmayın
- Uzun süreli kullanımda ara verin

## 🎯 En İyi Uygulamalar

### Verimlilik İçin
1. Sabah erken saatlerde çalıştırın
2. Proxy rotasyonunu aktif tutun
3. Bildirimları açık tutun
4. Veritabanını düzenli yedekleyin

### Güvenlik İçin
1. VPN kullanın
2. Düzenli IP değiştirin
3. Session'ları temizleyin
4. Log dosyalarını kontrol edin

### Başarı İçin
1. Tercih edilen tarihleri belirleyin
2. Otomatik rezervasyonu aktifleştirin
3. Sürekli taramayı açık tutun
4. API kredilerinizi takip edin

## ⚖️ Yasal Uyarılar

Bu yazılım yalnızca eğitim ve araştırma amaçlıdır. Kullanıcılar:

- Yerel yasalara uygun davranmakla sorumludur
- Platform kullanım şartlarını ihlal etmemelidir
- Ticari kullanımda lisans gereksinimlerini kontrol etmelidir
- Veri koruma yasalarına (GDPR, KVKK) uymalıdır

Yazılım geliştiricileri herhangi bir yasal sorumluluk kabul etmemektedir.

## 🏁 Sonuç

Bu gelişmiş VFS bot, professional seviyede randevu otomasyonu sağlayan kapsamlı bir çözümdür. Tüm modern bot algılama sistemlerine karşı koruma sağlarken, kullanıcı dostu arayüzü ile kolay kullanım sunar.

$300 seviyesindeki tüm özellikler dahil edilmiştir:
- Proxy rotasyonu
- Sürekli tarama
- Otomatik rezervasyon
- Bildirim sistemleri
- Veritabanı yönetimi
- Session koruması
- Rate limiting
- Gelişmiş anti-detection

Sorumlu kullanım ile başarılı sonuçlar elde edebilirsiniz.

---

**Not**: Bu dokümantasyon sürekli güncellenmektedir. En son sürümü kontrol etmeyi unutmayın.