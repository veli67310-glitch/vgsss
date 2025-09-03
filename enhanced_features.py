# enhanced_features.py - Gelişmiş VFS Bot Özellikleri

import json
import sqlite3
import threading
import random
import time
from datetime import datetime, timedelta
import requests
from selenium.webdriver.common.by import By

class ProxyManager:
    """Çoklu Proxy Yönetimi"""
    
    def __init__(self):
        self.proxies = []
        self.current_index = 0
        self.failed_proxies = set()
        
    def load_proxies(self, proxy_file="proxies.txt"):
        """Proxy listesini yükle"""
        try:
            with open(proxy_file, 'r') as f:
                for line in f:
                    proxy = line.strip()
                    if proxy and ':' in proxy:
                        self.proxies.append(proxy)
            print(f"✅ {len(self.proxies)} proxy yüklendi")
        except FileNotFoundError:
            print("⚠️ Proxy dosyası bulunamadı")
    
    def get_next_proxy(self):
        """Sonraki proxy'yi al"""
        if not self.proxies:
            return None
            
        for _ in range(len(self.proxies)):
            proxy = self.proxies[self.current_index]
            self.current_index = (self.current_index + 1) % len(self.proxies)
            
            if proxy not in self.failed_proxies:
                return proxy
                
        return None
    
    def mark_failed(self, proxy):
        """Başarısız proxy'yi işaretle"""
        self.failed_proxies.add(proxy)

class AppointmentScanner:
    """Gelişmiş Randevu Tarama Sistemi"""
    
    def __init__(self, config):
        self.config = config
        self.scan_intervals = [30, 60, 120, 300]  # saniye
        self.is_scanning = False
        self.scan_thread = None
        
    def start_continuous_scan(self, driver, tab_number):
        """Sürekli randevu tarama başlat"""
        self.is_scanning = True
        self.scan_thread = threading.Thread(
            target=self._scan_loop, 
            args=(driver, tab_number)
        )
        self.scan_thread.daemon = True
        self.scan_thread.start()
        print(f"🔍 Sekme {tab_number}: Sürekli randevu tarama başlatıldı")
    
    def _scan_loop(self, driver, tab_number):
        """Tarama döngüsü"""
        while self.is_scanning:
            try:
                available_slots = self._check_appointments(driver, tab_number)
                if available_slots:
                    print(f"🎯 Sekme {tab_number}: {len(available_slots)} randevu bulundu!")
                    self._notify_available_appointments(available_slots, tab_number)
                    
                interval = random.choice(self.scan_intervals)
                time.sleep(interval)
                
            except Exception as e:
                print(f"❌ Tarama hatası: {str(e)}")
                time.sleep(60)
    
    def _check_appointments(self, driver, tab_number):
        """Mevcut randevuları kontrol et"""
        try:
            # Randevu sayfasını yenile
            driver.refresh()
            time.sleep(random.uniform(3, 7))
            
            # Mevcut slot'ları ara
            slot_selectors = [
                ".appointment-slot.available",
                ".time-slot:not(.disabled)",
                ".available-time",
                "[data-available='true']",
                ".slot.free"
            ]
            
            available_slots = []
            for selector in slot_selectors:
                try:
                    slots = driver.find_elements(By.CSS_SELECTOR, selector)
                    for slot in slots:
                        if slot.is_displayed() and slot.is_enabled():
                            slot_text = slot.text.strip()
                            if slot_text:
                                available_slots.append({
                                    'time': slot_text,
                                    'element': slot,
                                    'date': datetime.now().strftime('%Y-%m-%d')
                                })
                except:
                    continue
            
            return available_slots
            
        except Exception as e:
            print(f"❌ Randevu kontrol hatası: {str(e)}")
            return []
    
    def _notify_available_appointments(self, slots, tab_number):
        """Mevcut randevuları bildir"""
        for slot in slots:
            print(f"📅 Sekme {tab_number}: Müsait randevu - {slot['date']} {slot['time']}")
            # Telegram/Discord bildirimi buraya eklenebilir

class DatabaseManager:
    """Veritabanı Yönetimi"""
    
    def __init__(self, db_path="vfs_bot.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Veritabanını başlat"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Sessions tablosu
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY,
                tab_number INTEGER,
                email TEXT,
                status TEXT,
                start_time TIMESTAMP,
                last_activity TIMESTAMP,
                success_steps TEXT
            )
        ''')
        
        # Appointments tablosu
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY,
                tab_number INTEGER,
                date TEXT,
                time TEXT,
                status TEXT,
                created_at TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def log_session(self, tab_number, email, status):
        """Session kaydı"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO sessions (tab_number, email, status, start_time, last_activity)
            VALUES (?, ?, ?, ?, ?)
        ''', (tab_number, email, status, datetime.now(), datetime.now()))
        
        conn.commit()
        conn.close()
    
    def log_appointment(self, tab_number, date, time, status):
        """Randevu kaydı"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO appointments (tab_number, date, time, status, created_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (tab_number, date, time, status, datetime.now()))
        
        conn.commit()
        conn.close()

class NotificationSystem:
    """Bildirim Sistemi"""
    
    def __init__(self, config):
        self.telegram_token = getattr(config, 'TELEGRAM_BOT_TOKEN', None)
        self.telegram_chat_id = getattr(config, 'TELEGRAM_CHAT_ID', None)
        self.discord_webhook = getattr(config, 'DISCORD_WEBHOOK', None)
        
    def send_telegram_message(self, message):
        """Telegram mesajı gönder"""
        if not self.telegram_token or not self.telegram_chat_id:
            return False
            
        try:
            url = f"https://api.telegram.org/bot{self.telegram_token}/sendMessage"
            data = {
                'chat_id': self.telegram_chat_id,
                'text': message,
                'parse_mode': 'HTML'
            }
            response = requests.post(url, data=data, timeout=10)
            return response.status_code == 200
        except:
            return False
    
    def send_discord_message(self, message):
        """Discord webhook mesajı"""
        if not self.discord_webhook:
            return False
            
        try:
            data = {'content': message}
            response = requests.post(self.discord_webhook, json=data, timeout=10)
            return response.status_code == 204
        except:
            return False
    
    def notify_appointment_found(self, tab_number, appointments):
        """Randevu bulundu bildirimi"""
        message = f"🎉 Sekme {tab_number}: Randevu bulundu!\n"
        for apt in appointments:
            message += f"📅 {apt['date']} - {apt['time']}\n"
        
        self.send_telegram_message(message)
        self.send_discord_message(message)

class SessionManager:
    """Gelişmiş Session Yönetimi"""
    
    def __init__(self):
        self.sessions = {}
        self.session_file = "sessions.json"
        
    def save_session(self, driver, tab_number):
        """Session verilerini kaydet"""
        try:
            cookies = driver.get_cookies()
            current_url = driver.current_url
            local_storage = driver.execute_script("return window.localStorage;")
            session_storage = driver.execute_script("return window.sessionStorage;")
            
            session_data = {
                'cookies': cookies,
                'current_url': current_url,
                'local_storage': local_storage,
                'session_storage': session_storage,
                'timestamp': datetime.now().isoformat()
            }
            
            self.sessions[f"tab_{tab_number}"] = session_data
            
            with open(self.session_file, 'w') as f:
                json.dump(self.sessions, f, indent=2)
                
            print(f"💾 Sekme {tab_number}: Session kaydedildi")
            return True
            
        except Exception as e:
            print(f"❌ Session kaydetme hatası: {str(e)}")
            return False
    
    def restore_session(self, driver, tab_number):
        """Session'ı geri yükle"""
        try:
            with open(self.session_file, 'r') as f:
                self.sessions = json.load(f)
                
            session_key = f"tab_{tab_number}"
            if session_key not in self.sessions:
                return False
                
            session_data = self.sessions[session_key]
            
            # URL'ye git
            driver.get(session_data['current_url'])
            time.sleep(3)
            
            # Cookies'leri geri yükle
            for cookie in session_data['cookies']:
                try:
                    driver.add_cookie(cookie)
                except:
                    pass
            
            # Local ve Session Storage'ı geri yükle
            for key, value in session_data.get('local_storage', {}).items():
                try:
                    driver.execute_script(f"window.localStorage.setItem('{key}', '{value}');")
                except:
                    pass
                    
            for key, value in session_data.get('session_storage', {}).items():
                try:
                    driver.execute_script(f"window.sessionStorage.setItem('{key}', '{value}');")
                except:
                    pass
            
            # Sayfayı yenile
            driver.refresh()
            time.sleep(5)
            
            print(f"🔄 Sekme {tab_number}: Session geri yüklendi")
            return True
            
        except Exception as e:
            print(f"❌ Session geri yükleme hatası: {str(e)}")
            return False

class DateRangeSelector:
    """Gelişmiş Tarih Seçimi"""
    
    def __init__(self, preferred_dates=None):
        self.preferred_dates = preferred_dates or []
        self.date_flexibility = 30  # gün
        
    def select_optimal_date(self, driver, tab_number):
        """En uygun tarihi seç"""
        try:
            # Tarih seçici elementi bul
            date_selectors = [
                ".date-picker",
                ".calendar",
                "input[type='date']",
                ".flatpickr-input",
                "#appointment-date"
            ]
            
            date_picker = None
            for selector in date_selectors:
                try:
                    element = driver.find_element(By.CSS_SELECTOR, selector)
                    if element.is_displayed():
                        date_picker = element
                        break
                except:
                    continue
            
            if not date_picker:
                print(f"⚠️ Sekme {tab_number}: Tarih seçici bulunamadı")
                return False
            
            # Tarihleri sırala (tercih edilen önce)
            target_dates = self._generate_target_dates()
            
            for target_date in target_dates:
                if self._try_select_date(driver, date_picker, target_date, tab_number):
                    return True
            
            return False
            
        except Exception as e:
            print(f"❌ Tarih seçimi hatası: {str(e)}")
            return False
    
    def _generate_target_dates(self):
        """Hedef tarih listesi oluştur"""
        dates = []
        
        # Tercih edilen tarihler önce
        for date_str in self.preferred_dates:
            try:
                date = datetime.strptime(date_str, '%Y-%m-%d')
                if date > datetime.now():
                    dates.append(date)
            except:
                pass
        
        # Esnek tarihler ekle
        start_date = datetime.now() + timedelta(days=1)
        for i in range(self.date_flexibility):
            date = start_date + timedelta(days=i)
            if date not in dates:
                dates.append(date)
        
        return sorted(dates)
    
    def _try_select_date(self, driver, date_picker, target_date, tab_number):
        """Belirli bir tarihi seçmeyi dene"""
        try:
            date_str = target_date.strftime('%Y-%m-%d')
            
            # Tarih input'una değer ata
            driver.execute_script(
                f"arguments[0].value = '{date_str}';"
                "arguments[0].dispatchEvent(new Event('change', { bubbles: true }));",
                date_picker
            )
            
            time.sleep(2)
            
            # Mevcut slot'ları kontrol et
            available_slots = self._check_available_slots_for_date(driver, target_date)
            
            if available_slots:
                print(f"📅 Sekme {tab_number}: {date_str} için {len(available_slots)} slot bulundu")
                return True
            
            return False
            
        except Exception as e:
            print(f"❌ Tarih seçme hatası: {str(e)}")
            return False
    
    def _check_available_slots_for_date(self, driver, date):
        """Belirli bir tarih için mevcut slot'ları kontrol et"""
        try:
            time.sleep(3)  # Takvimin yüklenmesini bekle
            
            slot_selectors = [
                ".available-slot",
                ".time-slot:not(.disabled)",
                ".appointment-time.available"
            ]
            
            for selector in slot_selectors:
                try:
                    slots = driver.find_elements(By.CSS_SELECTOR, selector)
                    available = [s for s in slots if s.is_displayed() and s.is_enabled()]
                    if available:
                        return available
                except:
                    continue
            
            return []
            
        except:
            return []

class AutoBooking:
    """Otomatik Randevu Alma"""
    
    def __init__(self, config, notification_system):
        self.config = config
        self.notification_system = notification_system
        self.booking_attempts = 0
        self.max_attempts = 5
    
    def attempt_booking(self, driver, available_slots, tab_number):
        """Randevu alma denemesi"""
        self.booking_attempts += 1
        
        if self.booking_attempts > self.max_attempts:
            print(f"⚠️ Sekme {tab_number}: Maksimum deneme sayısına ulaşıldı")
            return False
        
        try:
            # En uygun slot'ı seç
            best_slot = self._select_best_slot(available_slots)
            
            if not best_slot:
                return False
            
            # Slot'a tıkla
            driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth'});", best_slot['element'])
            time.sleep(random.uniform(1, 3))
            
            driver.execute_script("arguments[0].click();", best_slot['element'])
            print(f"🎯 Sekme {tab_number}: Slot seçildi - {best_slot['time']}")
            
            time.sleep(random.uniform(2, 5))
            
            # Konfirmasyona git
            if self._confirm_booking(driver, tab_number):
                self._handle_booking_success(best_slot, tab_number)
                return True
            
            return False
            
        except Exception as e:
            print(f"❌ Randevu alma hatası: {str(e)}")
            return False
    
    def _select_best_slot(self, slots):
        """En iyi slot'ı seç"""
        if not slots:
            return None
        
        # Sabah saatleri tercih et (09:00-12:00)
        morning_slots = []
        for slot in slots:
            time_text = slot.get('time', '').lower()
            if any(hour in time_text for hour in ['09:', '10:', '11:', '12:']):
                morning_slots.append(slot)
        
        return morning_slots[0] if morning_slots else slots[0]
    
    def _confirm_booking(self, driver, tab_number):
        """Randevuyu onayla"""
        try:
            # Onay butonlarını ara
            confirm_selectors = [
                ".confirm-booking",
                ".book-appointment",
                "button[type='submit']",
                "#confirm-btn",
                ".btn-confirm"
            ]
            
            confirm_xpaths = [
                "//button[contains(text(), 'Onayla')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(text(), 'Book')]",
                "//button[contains(text(), 'Rezerve')]"
            ]
            
            # CSS selectors dene
            for selector in confirm_selectors:
                try:
                    button = driver.find_element(By.CSS_SELECTOR, selector)
                    if button.is_displayed() and button.is_enabled():
                        driver.execute_script("arguments[0].click();", button)
                        print(f"✅ Sekme {tab_number}: Onay butonu tıklandı")
                        time.sleep(5)
                        return True
                except:
                    continue
            
            # XPath selectors dene
            for xpath in confirm_xpaths:
                try:
                    button = driver.find_element(By.XPATH, xpath)
                    if button.is_displayed() and button.is_enabled():
                        driver.execute_script("arguments[0].click();", button)
                        print(f"✅ Sekme {tab_number}: Onay butonu tıklandı (XPath)")
                        time.sleep(5)
                        return True
                except:
                    continue
            
            print(f"⚠️ Sekme {tab_number}: Onay butonu bulunamadı")
            return False
            
        except Exception as e:
            print(f"❌ Onaylama hatası: {str(e)}")
            return False
    
    def _handle_booking_success(self, slot, tab_number):
        """Başarılı randevu alma işlemi"""
        success_message = f"🎉 RANDEVU ALINDI!\nSekme: {tab_number}\nTarih: {slot.get('date')}\nSaat: {slot.get('time')}"
        print(success_message)
        
        # Bildirimleri gönder
        self.notification_system.notify_appointment_found(tab_number, [slot])
        
        # Veritabanına kaydet
        db = DatabaseManager()
        db.log_appointment(tab_number, slot.get('date'), slot.get('time'), 'BOOKED')

class RateLimiter:
    """Istek Hızı Sınırlayıcı"""
    
    def __init__(self):
        self.request_times = []
        self.max_requests = 60  # dakikada
        self.time_window = 60   # saniye
    
    def can_make_request(self):
        """İstek yapılabilir mi kontrol et"""
        now = time.time()
        
        # Eski kayıtları temizle
        self.request_times = [t for t in self.request_times if now - t < self.time_window]
        
        # Limit kontrolü
        if len(self.request_times) >= self.max_requests:
            return False
        
        self.request_times.append(now)
        return True
    
    def wait_if_needed(self):
        """Gerekirse bekle"""
        if not self.can_make_request():
            wait_time = self.time_window - (time.time() - self.request_times[0])
            if wait_time > 0:
                print(f"⏳ Rate limit - {wait_time:.1f} saniye bekleniyor...")
                time.sleep(wait_time)
