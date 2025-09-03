# account_lock_handler.py - Hesap Kilitleme Tespiti ve Yeni Sekme Açma Sistemi
import time
import logging
import threading

class AccountLockHandler:
    """Hesap kilitleme tespiti ve yeni sekme yöneticisi"""
    
    def __init__(self, main_bot_instance):
        self.main_bot = main_bot_instance
        self.logger = logging.getLogger(__name__)
        self.locked_accounts = set()  # Kilitli hesapları takip et
        self.retry_attempts = {}  # Her hesap için deneme sayısı
        self.max_retries = 5  # Maksimum deneme sayısı
        self.retry_delay = 300  # 5 dakika bekleme süresi
        
    def check_account_status(self, driver, tab_number):
        """Hesap durumunu kontrol et"""
        try:
            current_url = driver.current_url.lower()
            page_source = driver.page_source.lower()
            page_title = driver.title.lower() if driver.title else ""
            
            # Hesap kilitleme göstergeleri
            lock_indicators = [
                # URL göstergeleri
                'locked' in current_url,
                'blocked' in current_url,
                'suspended' in current_url,
                'disabled' in current_url,
                'banned' in current_url,
                'kilitli' in current_url,
                'engellendi' in current_url,
                
                # Sayfa içeriği göstergeleri
                'account locked' in page_source,
                'account suspended' in page_source,
                'account disabled' in page_source,
                'account blocked' in page_source,
                'hesap kilitli' in page_source,
                'hesap engellenmiş' in page_source,
                'hesap askıya alındı' in page_source,
                'geçici olarak devre dışı' in page_source,
                'temporarily locked' in page_source,
                'temporarily suspended' in page_source,
                'too many attempts' in page_source,
                'çok fazla deneme' in page_source,
                'suspicious activity' in page_source,
                'şüpheli aktivite' in page_source,
                'login attempts exceeded' in page_source,
                'giriş denemesi aşıldı' in page_source,
                
                # Başlık göstergeleri
                'locked' in page_title,
                'suspended' in page_title,
                'blocked' in page_title,
                'kilitli' in page_title
            ]
            
            if any(lock_indicators):
                self.logger.warning(f"Sekme {tab_number}: Hesap kilitleme tespit edildi!")
                return "locked"
            
            # Rate limiting / çok fazla istek göstergeleri
            rate_limit_indicators = [
                'rate limit' in page_source,
                'too many requests' in page_source,
                'çok fazla istek' in page_source,
                'please wait' in page_source,
                'lütfen bekleyin' in page_source,
                'server busy' in page_source,
                'sunucu meşgul' in page_source,
                'try again later' in page_source,
                'daha sonra tekrar deneyin' in page_source,
                'quota exceeded' in page_source,
                'limit aşıldı' in page_source
            ]
            
            if any(rate_limit_indicators):
                self.logger.warning(f"Sekme {tab_number}: Rate limiting tespit edildi!")
                return "rate_limited"
            
            # CAPTCHA veya doğrulama gerekliliği
            verification_indicators = [
                'verification required' in page_source,
                'doğrulama gerekli' in page_source,
                'please verify' in page_source,
                'lütfen doğrulayın' in page_source,
                'security check' in page_source,
                'güvenlik kontrolü' in page_source,
                'prove you are human' in page_source,
                'robot olmadığınızı kanıtlayın' in page_source
            ]
            
            if any(verification_indicators):
                self.logger.warning(f"Sekme {tab_number}: Ek doğrulama gerekli!")
                return "verification_required"
            
            # 403 Forbidden kontrol
            if '403' in page_source or 'forbidden' in page_source.lower():
                self.logger.warning(f"Sekme {tab_number}: 403 Forbidden tespit edildi!")
                return "forbidden"
            
            return "active"
            
        except Exception as e:
            self.logger.error(f"Hesap durumu kontrolü hatası: {str(e)}")
            return "unknown"
    
    def handle_account_lock(self, driver, tab_number, person_data):
        """Hesap kilitleme durumunu ele al"""
        try:
            account_email = person_data.get('email', f'user_{tab_number}')
            self.logger.info(f"Sekme {tab_number}: Hesap kilitleme işlemi başlatılıyor - {account_email}")
            
            # Bu hesabı kilitli olarak işaretle
            self.locked_accounts.add(account_email)
            
            # Retry sayacını güncelle
            if account_email not in self.retry_attempts:
                self.retry_attempts[account_email] = 0
            
            self.retry_attempts[account_email] += 1
            
            # Maksimum deneme sayısını kontrol et
            if self.retry_attempts[account_email] > self.max_retries:
                self.logger.error(f"Sekme {tab_number}: {account_email} için maksimum deneme sayısı aşıldı")
                print(f"UYARI: {account_email} hesabı için maksimum deneme sayısı aşıldı!")
                print(f"Bu hesap için otomatik deneme durduruldu.")
                return False
            
            # Kullanıcıyı bilgilendir
            self._show_lock_notification(tab_number, account_email, self.retry_attempts[account_email])
            
            # Bekleme süresi uygula
            wait_time = self.retry_delay * self.retry_attempts[account_email]  # Her denemede artan bekleme
            self.logger.info(f"Sekme {tab_number}: {wait_time} saniye bekleme süresi başlatılıyor...")
            
            # Countdown gösterimi
            self._show_countdown(wait_time, tab_number)
            
            # Yeni sekme aç
            return self._open_new_tab_for_locked_account(person_data, tab_number)
            
        except Exception as e:
            self.logger.error(f"Hesap kilitleme işleme hatası: {str(e)}")
            return False
    
    def _show_lock_notification(self, tab_number, email, attempt_count):
        """Kilitleme bildirimi göster"""
        try:
            print(f"\n{'='*70}")
            print(f"⚠️  HESAP KİLİTLENME TESPİT EDİLDİ - SEKME {tab_number}")
            print(f"{'='*70}")
            print(f"📧 Hesap: {email}")
            print(f"🔄 Deneme: {attempt_count}/{self.max_retries}")
            print(f"🕒 Durum: Site yoğunluğu nedeniyle geçici kilitleme")
            print(f"\n🤖 BOT AKSIYONU:")
            print(f"   1. Mevcut sekme kapatılacak")
            print(f"   2. Bekleme süresi uygulanacak")
            print(f"   3. Yeni sekme açılacak")
            print(f"   4. Aynı kişi için işlem devam edecek")
            print(f"\n⏳ Bot otomatik olarak yeni deneme yapacak...")
            print(f"{'='*70}\n")
            
        except Exception as e:
            self.logger.error(f"Bildirim gösterimi hatası: {str(e)}")
    
    def _show_countdown(self, wait_time, tab_number):
        """Countdown göster"""
        try:
            print(f"⏳ Sekme {tab_number}: Bekleme süresi başladı ({wait_time} saniye)...")
            
            # İlk 30 saniye detaylı countdown
            if wait_time > 30:
                for remaining in range(30, 0, -1):
                    print(f"⏱️  Kalan süre: {remaining} saniye (sonra hızlı bekleme)", end='\r')
                    time.sleep(1)
                
                # Geri kalan süreyi hızlı geç
                remaining_time = wait_time - 30
                print(f"\n⏳ Hızlı bekleme modu: {remaining_time} saniye...")
                time.sleep(remaining_time)
            else:
                # Kısa süreler için normal countdown
                for remaining in range(int(wait_time), 0, -1):
                    print(f"⏱️  Kalan süre: {remaining} saniye", end='\r')
                    time.sleep(1)
            
            print(f"\n✅ Sekme {tab_number}: Bekleme süresi tamamlandı!")
            
        except Exception as e:
            self.logger.error(f"Countdown hatası: {str(e)}")
            time.sleep(wait_time)  # Fallback
    
    def _open_new_tab_for_locked_account(self, person_data, old_tab_number):
        """Kilitli hesap için yeni sekme aç"""
        try:
            self.logger.info(f"Kilitli hesap için yeni sekme açılıyor...")
            
            # Yeni sekme numarası belirle
            new_tab_number = len(self.main_bot.drivers) + 1
            
            # Mevcut kilitli sekmeyi kapat
            try:
                if old_tab_number <= len(self.main_bot.drivers):
                    old_driver = self.main_bot.drivers[old_tab_number - 1]
                    old_driver.quit()
                    self.logger.info(f"Sekme {old_tab_number} kapatıldı")
            except Exception as e:
                self.logger.warning(f"Eski sekme kapatma hatası: {str(e)}")
            
            print(f"\n🔄 YENİ SEKME AÇILIYOR:")
            print(f"   📧 Hesap: {person_data.get('email', 'Bilinmeyen')}")
            print(f"   🆔 Yeni Sekme: {new_tab_number}")
            print(f"   🎯 Hedef: Randevu alma işlemine devam")
            print(f"   ⚡ Gelişmiş anti-detection aktif\n")
            
            # Yeni sekmeyi thread ile başlat
            retry_thread = threading.Thread(
                target=self._process_retry_tab,
                args=(person_data, new_tab_number),
                daemon=True
            )
            retry_thread.start()
            
            return True
            
        except Exception as e:
            self.logger.error(f"Yeni sekme açma hatası: {str(e)}")
            return False
    
    def _process_retry_tab(self, person_data, tab_number):
        """Retry sekmesini işle"""
        try:
            self.logger.info(f"Sekme {tab_number}: Retry işlemi başlatılıyor...")
            
            # Ana bot'un process_single_tab metodunu çağır
            success = self.main_bot.process_single_tab(tab_number)
            
            if success:
                self.logger.info(f"Sekme {tab_number}: Retry işlemi başarılı!")
                # Başarılı olursa hesabı kilitli listesinden çıkar
                account_email = person_data.get('email', f'user_{tab_number}')
                self.locked_accounts.discard(account_email)
            else:
                self.logger.warning(f"Sekme {tab_number}: Retry işlemi başarısız")
                # Başarısız olursa tekrar kontrol et
                self._schedule_next_retry(person_data, tab_number)
                
        except Exception as e:
            self.logger.error(f"Retry işleme hatası: {str(e)}")
    
    def _schedule_next_retry(self, person_data, tab_number):
        """Sonraki retry'yi planla"""
        try:
            account_email = person_data.get('email', f'user_{tab_number}')
            
            # Maksimum deneme sayısını kontrol et
            if self.retry_attempts.get(account_email, 0) >= self.max_retries:
                self.logger.error(f"Sekme {tab_number}: Maksimum retry sayısı aşıldı")
                return
            
            # Exponential backoff ile bekleme süresi
            next_wait = self.retry_delay * (2 ** self.retry_attempts.get(account_email, 0))
            next_wait = min(next_wait, 1800)  # Maksimum 30 dakika
            
            self.logger.info(f"Sekme {tab_number}: {next_wait} saniye sonra tekrar denenecek")
            
            # Zamanlayıcı ile tekrar dene
            retry_timer = threading.Timer(
                next_wait,
                self._process_retry_tab,
                args=(person_data, tab_number)
            )
            retry_timer.daemon = True
            retry_timer.start()
            
        except Exception as e:
            self.logger.error(f"Sonraki retry planlama hatası: {str(e)}")
    
    def get_locked_accounts_status(self):
        """Kilitli hesapların durumunu al"""
        return {
            'locked_accounts': list(self.locked_accounts),
            'retry_attempts': dict(self.retry_attempts),
            'total_locked': len(self.locked_accounts)
        }
    
    def reset_account_status(self, email):
        """Hesap durumunu sıfırla"""
        try:
            self.locked_accounts.discard(email)
            self.retry_attempts.pop(email, None)
            self.logger.info(f"Hesap durumu sıfırlandı: {email}")
            return True
        except Exception as e:
            self.logger.error(f"Hesap durumu sıfırlama hatası: {str(e)}")
            return False

# Navigation handler'a entegrasyon:
def check_page_status_with_lock_detection(self, driver, tab_number):
    """Sayfa durumu kontrolü - Hesap kilitleme tespiti ile"""
    try:
        # Önce hesap durumunu kontrol et
        if hasattr(self, 'account_lock_handler'):
            account_status = self.account_lock_handler.check_account_status(driver, tab_number)
            
            if account_status in ['locked', 'rate_limited', 'verification_required']:
                return account_status
        
        # Normal sayfa durumu kontrolü
        return self.check_page_status(driver, tab_number)
        
    except Exception as e:
        self.logger.error(f"Gelişmiş sayfa durumu kontrolü hatası: {str(e)}")
        return "error"

# Ana bot'a entegrasyon:
def integrate_account_lock_handler():
    """Ana bot sınıfına entegrasyon kodu"""
    integration_code = """
    # Ana bot sınıfının __init__ metoduna ekle:
    def __init__(self):
        # ... mevcut kodlar ...
        self.account_lock_handler = AccountLockHandler(self)
    
    # _handle_post_login_flow metoduna ekle:
    def _handle_post_login_flow(self, driver, tab_number):
        try:
            # ... mevcut kod ...
            
            while current_step < max_steps:
                current_step += 1
                
                # Sayfa durumunu kontrol et
                page_status = self.navigation_handler.check_page_status(driver, tab_number)
                
                # YENİ: Hesap kilitleme kontrolü
                if page_status in ['locked', 'rate_limited', 'verification_required']:
                    print(f"Sekme {tab_number}: Hesap problemi tespit edildi: {page_status}")
                    
                    # Kişi verilerini al
                    person_index = (tab_number - 1) % len(Config.PERSON_DATA)
                    person = Config.PERSON_DATA[person_index]
                    
                    # Hesap kilitleme işlemini başlat
                    lock_result = self.account_lock_handler.handle_account_lock(driver, tab_number, person)
                    
                    if lock_result:
                        print(f"Sekme {tab_number}: Yeni sekme açılıyor...")
                        return True  # Bu sekme için işlem bitti
                    else:
                        print(f"Sekme {tab_number}: Hesap kilitleme işlemi başarısız")
                        break
                
                # ... diğer sayfa durumları ...
        except Exception as e:
            # ... hata yönetimi ...
    """
    return integration_code