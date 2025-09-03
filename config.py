# config.py - Konfigürasyon ayarları
from pathlib import Path

class Config:
    """Bot konfigürasyon ayarları"""
    
    # Temel ayarlar
    TARGET_URL = "https://visa.vfsglobal.com/tur/tr/bgr/login"
    
    # Giriş bilgileri - Buraya kendi bilgilerinizi girin
    EMAIL = "baranasln1122@gmail.com"
    PASSWORD = "Ns5079sm?"
    
    # CapSolver API ayarları
    CAPSOLVER_API_KEY = "CAP-F853A9836AECE44F5D4D1C94737A14E6A26DD88C510E4505FC403B2BE15537E7"
    CAPSOLVER_API_URL = "https://api.capsolver.com"
    
    # SMS Gateway ayarları
    PHONE_NUMBER = "+905511905722"
    SMS_GATEWAY_URL = "https://api.sms-gate.app"
    SMS_USERNAME = "J1BYZ8"
    SMS_PASSWORD = "wlxdvivx5k2mvw"
    
    # WebDriver ayarları
    WEBDRIVER_DIR = Path(__file__).parent / "webdriver"
    DOWNLOAD_TIMEOUT = 300  # 5 dakika
    
    # Zaman aşımı ayarları
    PAGE_LOAD_TIMEOUT = 30
    ELEMENT_TIMEOUT = 15
    SMS_TIMEOUT = 120
    CAPTCHA_TIMEOUT = 120
    MANUAL_TIMEOUT = 300
    
    # Sekme ayarları
    DEFAULT_TAB_COUNT = 1
    TAB_DELAY = 20  # sekmeler arası bekleme süresi (saniye)
    
    # Kişi verileri (her sekme için farklı)
    PERSON_DATA = [
        {
            'first_name': 'Ahmet',
            'last_name': 'Yılmaz',
            'passport_number': 'T12345678',
            'birth_date': '15/05/1990',
            'passport_expiry': '15/05/2030',
            'email': 'ahmet.yilmaz@example.com',
            'phone': '+905551234567',
            'nationality': 'Türkiye'
        },
        {
            'first_name': 'Ayşe',
            'last_name': 'Demir',
            'passport_number': 'T87654321',
            'birth_date': '20/08/1985',
            'passport_expiry': '20/08/2029',
            'email': 'ayse.demir@example.com',
            'phone': '+905559876543',
            'nationality': 'Türkiye'
        },
        {
            'first_name': 'Mehmet',
            'last_name': 'Kaya',
            'passport_number': 'T11223344',
            'birth_date': '10/12/1995',
            'passport_expiry': '10/12/2031',
            'email': 'mehmet.kaya@example.com',
            'phone': '+905551122334',
            'nationality': 'Türkiye'
        }
    ]
    
    # Element selectors
    EMAIL_SELECTORS = [
        "input[type='email']",
        "input[name='email']",
        "input[name='username']",
        "input[id*='email']",
        "input[placeholder*='email']",
        "input[placeholder*='Email']",
        "input[placeholder*='E-mail']",
        "#mat-input-0"
    ]
    
    PASSWORD_SELECTORS = [
        "input[type='password']",
        "input[name='password']",
        "input[id*='password']",
        "input[placeholder*='password']",
        "input[placeholder*='Password']",
        "input[placeholder*='Şifre']",
        "#mat-input-1"
    ]
    
    LOGIN_BUTTON_SELECTORS = [
        "button[type='submit']",
        "input[type='submit']",
        "//button[contains(text(), 'Login')]",
        "//button[contains(text(), 'Giriş')]",
        "//button[contains(text(), 'Oturum')]",
        "//button[contains(text(), 'Sign')]",
        "//input[contains(@value, 'Login')]",
        ".login-btn",
        ".signin-btn",
        "#loginButton",
        "button.mat-raised-button",
        ".btn-primary"
    ]
    
    SMS_INPUT_SELECTORS = [
        "input[type='text'][maxlength='6']",
        "input[type='tel'][maxlength='6']",
        "input[type='number'][maxlength='6']",
        "input[maxlength='6']",
        "input[maxlength='5']",
        "input[maxlength='4']",
        "input[name*='code']",
        "input[name*='otp']",
        "input[name*='verification']",
        "input[name*='sms']",
        "input[id*='code']",
        "input[id*='otp']",
        "input[placeholder*='kod']",
        "input[placeholder*='code']",
        ".otp-input",
        ".verification-input"
    ]
    
    @classmethod
    def create_webdriver_dir(cls):
        """WebDriver klasörünü oluştur"""
        cls.WEBDRIVER_DIR.mkdir(exist_ok=True)
        return cls.WEBDRIVER_DIR