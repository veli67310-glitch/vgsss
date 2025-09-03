import random
import time

# enhanced_config.py'ye eklenecek hesap kilitleme ayarları

class GelismisConfig:
    # ... mevcut ayarlar ...
    
    # HESAP KİLİTLENME VE RETRY AYARLARI
    ACCOUNT_LOCK_HANDLING = {
        'enabled': True,                    # Hesap kilitleme tespiti aktif
        'max_retries': 5,                   # Maksimum deneme sayısı
        'base_retry_delay': 300,            # İlk bekleme süresi (5 dakika)
        'use_exponential_backoff': True,    # Artan bekleme süresi
        'max_retry_delay': 1800,            # Maksimum bekleme süresi (30 dakika)
        'auto_new_tab': True,               # Otomatik yeni sekme açma
        'close_locked_tab': True,           # Kilitli sekmeyi kapatma
        'reset_on_success': True,           # Başarıda retry sayacını sıfırlama
    }
    
    # HESAP KİLİTLENME TESPİT GOSTERGELERİ
    LOCK_DETECTION_KEYWORDS = {
        'account_locked': [
            'account locked', 'hesap kilitli', 'hesap engellenmiş',
            'account suspended', 'hesap askıya alındı',
            'account disabled', 'hesap devre dışı',
            'temporarily locked', 'geçici olarak kilitli',
            'access denied', 'erişim reddedildi'
        ],
        'rate_limited': [
            'rate limit', 'too many requests', 'çok fazla istek',
            'please wait', 'lütfen bekleyin', 'server busy',
            'sunucu meşgul', 'try again later', 'daha sonra deneyin',
            'quota exceeded', 'limit aşıldı'
        ],
        'verification_required': [
            'verification required', 'doğrulama gerekli',
            'security check', 'güvenlik kontrolü',
            'prove you are human', 'robot olmadığınızı kanıtlayın',
            'additional verification', 'ek doğrulama'
        ]
    }
    
    # BİLDİRİM AYARLARI
    LOCK_NOTIFICATIONS = {
        'show_detailed_info': True,         # Detaylı bilgi göster
        'show_countdown': True,             # Geri sayım göster
        'show_retry_count': True,           # Deneme sayısını göster
        'show_next_attempt_time': True,     # Sonraki deneme zamanı
        'console_updates': True,            # Konsol güncellemeleri
        'progress_indicators': True,        # İlerleme göstergeleri
    }
    
    # GELİŞMİŞ RETRY STRATEJİLERİ
    RETRY_STRATEGIES = {
        'strategy': 'smart',                # 'linear', 'exponential', 'smart'
        'randomize_delay': True,            # Bekleme sürelerini rastgele yap
        'randomize_range': 0.2,             # ±20% rastgeleleştirme
        'priority_handling': True,          # Öncelikli işlem
        'resource_monitoring': True,        # Kaynak kullanımı takibi
    }
    
    # HESAP YÖNETİMİ
    ACCOUNT_MANAGEMENT = {
        'track_locked_accounts': True,      # Kilitli hesapları takip et
        'persistent_tracking': False,       # Kalıcı takip (dosyaya kaydetme)
        'auto_reset_successful': True,      # Başarılıda otomatik sıfırlama
        'status_reporting': True,           # Durum raporlama
        'statistics_collection': True,      # İstatistik toplama
    }
    
    # THREAD YÖNETİMİ
    THREAD_MANAGEMENT = {
        'max_concurrent_retries': 3,        # Eş zamanlı maksimum retry
        'thread_timeout': 3600,             # Thread timeout (1 saat)
        'daemon_threads': True,             # Daemon thread kullanımı
        'thread_monitoring': True,          # Thread takibi
        'cleanup_on_exit': True,            # Çıkışta temizlik
    }
    
    # GÜVENLİK AYARLARI
    SECURITY_SETTINGS = {
        'ip_rotation_on_lock': False,       # Kilitleme durumunda IP değiştirme
        'user_agent_rotation': True,       # User agent değiştirme
        'clear_cookies_on_retry': True,     # Retry'da çerez temizleme
        'session_isolation': True,         # Session izolasyonu
        'anti_detection_boost': True,      # Artırılmış anti-detection
    }
    
    @classmethod
    def get_retry_delay(cls, attempt_count):
        """Retry gecikmesini hesapla"""
        base_delay = cls.ACCOUNT_LOCK_HANDLING['base_retry_delay']
        max_delay = cls.ACCOUNT_LOCK_HANDLING['max_retry_delay']
        
        if cls.ACCOUNT_LOCK_HANDLING['use_exponential_backoff']:
            # Exponential backoff
            delay = base_delay * (2 ** (attempt_count - 1))
        else:
            # Linear increase
            delay = base_delay * attempt_count
        
        # Maximum limiti uygula
        delay = min(delay, max_delay)
        
        # Randomization uygula
        if cls.RETRY_STRATEGIES['randomize_delay']:
            range_factor = cls.RETRY_STRATEGIES['randomize_range']
            randomization = random.uniform(-range_factor, range_factor)
            delay = delay * (1 + randomization)
        
        return int(delay)
    
    @classmethod
    def should_retry(cls, attempt_count, account_email=None):
        """Retry yapılıp yapılmayacağını kontrol et"""
        max_retries = cls.ACCOUNT_LOCK_HANDLING['max_retries']
        
        if attempt_count > max_retries:
            return False, f"Maksimum retry sayısı aşıldı ({max_retries})"
        
        return True, f"Retry yapılabilir ({attempt_count}/{max_retries})"
    
    @classmethod
    def get_lock_detection_patterns(cls):
        """Kilitleme tespit desenlerini al"""
        all_patterns = []
        for category, patterns in cls.LOCK_DETECTION_KEYWORDS.items():
            all_patterns.extend(patterns)
        return all_patterns

# Kullanım örnekleri:

def example_usage():
    """Hesap kilitleme sistemi kullanım örnekleri"""
    
    # Temel kullanım
    """
    Bot çalışırken:
    1. Normal işleyiş devam eder
    2. Hesap kilitleme tespit edilirse:
       - Kullanıcı bilgilendirilir
       - Mevcut sekme kapatılır  
       - Bekleme süresi uygulanır
       - Yeni sekme açılır
       - Aynı kişi için işlem devam eder
    3. Bu döngü randevu alınana kadar devam eder
    """
    
    # Özelleştirme örnekleri:
    
    # Maksimum retry sayısını artırma
    Config.ACCOUNT_LOCK_HANDLING['max_retries'] = 10
    
    # Bekleme süresini azaltma
    Config.ACCOUNT_LOCK_HANDLING['base_retry_delay'] = 180  # 3 dakika
    
    # Exponential backoff devre dışı bırakma
    Config.ACCOUNT_LOCK_HANDLING['use_exponential_backoff'] = False
    
    # Otomatik yeni sekme açmayı devre dışı bırakma
    Config.ACCOUNT_LOCK_HANDLING['auto_new_tab'] = False

# Monitoring ve debug fonksiyonları:

class LockHandlerMonitor:
    """Hesap kilitleme sistemi takibi"""
    
    def __init__(self):
        self.start_time = time.time()
        self.lock_events = []
        self.retry_events = []
        self.success_events = []
    
    def log_lock_event(self, account, tab_number, lock_type):
        """Kilitleme eventini kaydet"""
        event = {
            'timestamp': time.time(),
            'account': account,
            'tab_number': tab_number,
            'lock_type': lock_type,
            'elapsed_time': time.time() - self.start_time
        }
        self.lock_events.append(event)
    
    def log_retry_event(self, account, attempt_count, delay):
        """Retry eventini kaydet"""
        event = {
            'timestamp': time.time(),
            'account': account,
            'attempt_count': attempt_count,
            'delay': delay,
            'elapsed_time': time.time() - self.start_time
        }
        self.retry_events.append(event)
    
    def get_statistics(self):
        """İstatistikleri al"""
        return {
            'total_locks': len(self.lock_events),
            'total_retries': len(self.retry_events),
            'total_successes': len(self.success_events),
            'average_retry_delay': sum(e['delay'] for e in self.retry_events) / max(1, len(self.retry_events)),
            'most_problematic_accounts': self._get_problematic_accounts(),
            'uptime': time.time() - self.start_time
        }
    
    def _get_problematic_accounts(self):
        """En çok problem yaşayan hesapları al"""
        account_counts = {}
        for event in self.lock_events:
            account = event['account']
            account_counts[account] = account_counts.get(account, 0) + 1
        
        return sorted(account_counts.items(), key=lambda x: x[1], reverse=True)[:5]

# Test fonksiyonları:

def test_lock_detection():
    """Kilitleme tespitini test et"""
    test_pages = [
        "Your account has been temporarily locked due to suspicious activity",
        "Rate limit exceeded. Please try again later.",
        "Too many login attempts. Account suspended for 5 minutes",
        "Hesabınız geçici olarak engellenmiştir",
        "Çok fazla istek. Lütfen daha sonra tekrar deneyin"
    ]
    
    # Her test sayfası için tespit kontrolü
    for page_content in test_pages:
        # Tespit algoritmasını test et
        pass

# Geriye uyumluluk için
Config = GelismisConfig