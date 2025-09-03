# user_config.py - Kullanıcı ayarları
# Bu dosyayı kendi bilgilerinizle doldurun

# Giriş bilgileri
EMAIL = "your-email@example.com"
PASSWORD = "your-password"
PHONE_NUMBER = "+90XXXXXXXXXX"

# CapSolver API (CAPTCHA çözümü için)
CAPSOLVER_API_KEY = "your-capsolver-api-key"

# SMS Gateway ayarları
SMS_USERNAME = "your-sms-username"
SMS_PASSWORD = "your-sms-password"

# Bildirim sistemi (Opsiyonel)
TELEGRAM_BOT_TOKEN = ""  # Telegram bot token
TELEGRAM_CHAT_ID = ""    # Telegram chat ID
DISCORD_WEBHOOK = ""     # Discord webhook URL

# Proxy listesi (Opsiyonel)
PROXY_LIST = [
    # Format: "ip:port" veya "ip:port:username:password"
    # "127.0.0.1:8080",
]

# Randevu tercihleri
PREFERRED_DATES = [
    # Format: "YYYY-MM-DD"
    # "2024-12-25",
    # "2024-12-26"
]

# Gelişmiş ayarlar
AUTO_BOOKING_ENABLED = False  # Otomatik randevu alma
SCAN_ENABLED = True           # Sürekli tarama
PROXY_ENABLED = False         # Proxy kullanımı
DATABASE_ENABLED = True       # Veritabanı kayıt
SESSION_SAVE_ENABLED = True   # Session kaydetme
