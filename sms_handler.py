# sms_handler.py - SMS işleme modülü
import time
import requests
import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from config import Config

class SMSHandler:
    """SMS doğrulama işleyici sınıfı"""
    
    def __init__(self):
        self.gateway_url = Config.SMS_GATEWAY_URL
        self.username = Config.SMS_USERNAME
        self.password = Config.SMS_PASSWORD
        self.phone_number = Config.PHONE_NUMBER
    
    def handle_sms_verification(self, driver, tab_number):
        """SMS doğrulama işlemi"""
        try:
            print(f"🔐 Sekme {tab_number}: SMS doğrulama sayfası kontrol ediliyor...")
            
            # Sayfa yüklenmesini bekle
            time.sleep(3)
            
            # SMS input alanını bul
            sms_input = self._find_sms_input(driver, tab_number)
            if not sms_input:
                print(f"❌ Sekme {tab_number}: SMS kod alanı bulunamadı")
                return False
            
            # Otomatik SMS alma denemesi
            print(f"📱 Sekme {tab_number}: Otomatik SMS kodu alınmaya çalışılıyor...")
            verification_code = self.get_latest_sms(tab_number, timeout=Config.SMS_TIMEOUT)
            
            if verification_code:
                return self._auto_fill_sms_code(driver, sms_input, verification_code, tab_number)
            else:
                return self._manual_sms_input(driver, sms_input, tab_number)
                
        except Exception as e:
            print(f"❌ Sekme {tab_number}: SMS doğrulama genel hatası: {str(e)}")
            return False
    
    def _find_sms_input(self, driver, tab_number):
        """SMS kod input alanını bul"""
        wait = WebDriverWait(driver, 15)
        
        for selector in Config.SMS_INPUT_SELECTORS:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                for element in elements:
                    if element.is_displayed() and element.is_enabled():
                        print(f"✅ Sekme {tab_number}: SMS kod alanı bulundu: {selector}")
                        return element
            except Exception:
                continue
        
        # XPath ile alternatif arama
        xpath_selectors = [
            "//input[contains(@placeholder, 'kod')]",
            "//input[contains(@placeholder, 'code')]",
            "//input[contains(@name, 'otp')]",
            "//input[@maxlength='6']",
            "//input[@type='tel']"
        ]
        
        for xpath in xpath_selectors:
            try:
                element = driver.find_element(By.XPATH, xpath)
                if element.is_displayed() and element.is_enabled():
                    print(f"✅ Sekme {tab_number}: SMS kod alanı XPath ile bulundu")
                    return element
            except Exception:
                continue
        
        return None
    
    def get_latest_sms(self, tab_number, timeout=120):
        """En son SMS'i al"""
        try:
            print(f"📱 Sekme {tab_number}: SMS doğrulama kodu bekleniyor...")
            print(f"📞 Telefon: {self.phone_number}")
            
            start_time = time.time()
            last_message_id = None
            check_count = 0
            
            # İlk mesaj ID'sini al
            try:
                initial_response = requests.get(
                    f"{self.gateway_url}/messages",
                    auth=(self.username, self.password),
                    timeout=10
                )
                if initial_response.status_code == 200:
                    initial_data = initial_response.json()
                    if isinstance(initial_data, list) and len(initial_data) > 0:
                        last_message_id = initial_data[0].get('id')
            except Exception as e:
                print(f"⚠️ Sekme {tab_number}: İlk SMS kontrolü hatası: {str(e)}")
            
            while time.time() - start_time < timeout:
                try:
                    check_count += 1
                    
                    # SMS'leri kontrol et
                    response = requests.get(
                        f"{self.gateway_url}/messages",
                        auth=(self.username, self.password),
                        timeout=10
                    )
                    
                    if response.status_code == 200:
                        messages = response.json()
                        
                        if isinstance(messages, list) and len(messages) > 0:
                            latest_message = messages[0]
                            current_message_id = latest_message.get('id')
                            
                            # Yeni mesaj kontrolü
                            if current_message_id != last_message_id:
                                message_text = latest_message.get('message', '').lower()
                                sender = latest_message.get('from', '')
                                
                                print(f"📨 Sekme {tab_number}: Yeni SMS - Gönderen: {sender}")
                                print(f"📄 İçerik: {message_text[:100]}...")
                                
                                # Doğrulama kodu ara
                                code = self._extract_verification_code(message_text)
                                if code:
                                    print(f"🎯 Sekme {tab_number}: Doğrulama kodu bulundu: {code}")
                                    return code
                                
                                last_message_id = current_message_id
                    else:
                        if check_count % 10 == 0:
                            print(f"⚠️ SMS API yanıt kodu: {response.status_code}")
                    
                    # Durum göstergesi
                    if check_count % 5 == 0:
                        remaining_time = timeout - (time.time() - start_time)
                        print(f"⏳ Sekme {tab_number}: SMS bekleniyor... (Kalan: {int(remaining_time)}s)")
                    
                    # Bekleme
                    remaining_time = timeout - (time.time() - start_time)
                    if remaining_time > 0:
                        wait_time = min(5, remaining_time)
                        time.sleep(wait_time)
                    
                except requests.exceptions.Timeout:
                    print(f"⏰ Sekme {tab_number}: SMS API timeout")
                    time.sleep(3)
                except Exception as e:
                    if check_count % 10 == 0:
                        print(f"❌ Sekme {tab_number}: SMS kontrol hatası: {str(e)}")
                    time.sleep(3)
            
            print(f"\n⏰ Sekme {tab_number}: SMS timeout - {timeout}s içinde kod algılanamadı")
            return None
            
        except Exception as e:
            print(f"❌ Sekme {tab_number}: SMS Gateway genel hatası: {str(e)}")
            return None
    
    def _extract_verification_code(self, message_text):
        """Mesaj metninden doğrulama kodunu çıkar"""
        # VFS Global veya doğrulama kodu anahtar kelimeleri
        verification_keywords = [
            'vfs', 'visa', 'code', 'kod', 'doğrulama', 'verification',
            'otp', 'confirm', 'onay', 'security', 'güvenlik'
        ]
        
        if any(keyword in message_text for keyword in verification_keywords):
            # Kod pattern'ları (öncelik sırasıyla)
            code_patterns = [
                r'\b(\d{6})\b',  # 6 haneli kod (en yaygın)
                r'\b(\d{5})\b',  # 5 haneli kod
                r'\b(\d{4})\b',  # 4 haneli kod
                r'\b(\d{7})\b',  # 7 haneli kod
                r'\b(\d{8})\b',  # 8 haneli kod
                r'code[:\s]*(\d{4,8})',  # "code: 123456" formatı
                r'kod[:\s]*(\d{4,8})',   # "kod: 123456" formatı
            ]
            
            for pattern in code_patterns:
                matches = re.findall(pattern, message_text, re.IGNORECASE)
                if matches:
                    code = matches[0]
                    # Geçerli uzunlukta mı kontrol et
                    if 4 <= len(code) <= 8:
                        return code
        
        return None
    
    def _auto_fill_sms_code(self, driver, sms_input, verification_code, tab_number):
        """SMS kodunu otomatik doldur"""
        try:
            # Kodu gir
            sms_input.clear()
            time.sleep(0.5)
            sms_input.send_keys(verification_code)
            time.sleep(1)
            
            print(f"✅ Sekme {tab_number}: SMS kodu otomatik girildi: {verification_code}")
            
            # Submit butonunu bul ve tıkla
            if self._submit_verification_form(driver, tab_number):
                print(f"🎉 Sekme {tab_number}: SMS doğrulama otomatik tamamlandı!")
                time.sleep(3)
                return True
            else:
                print(f"⚠️ Sekme {tab_number}: Submit butonu bulunamadı, Enter deneniyor...")
                sms_input.send_keys(Keys.ENTER)
                time.sleep(3)
                return True
                
        except Exception as e:
            print(f"❌ Sekme {tab_number}: Otomatik SMS kod girişi hatası: {str(e)}")
            return False
    
    def _submit_verification_form(self, driver, tab_number):
        """Doğrulama formunu submit et"""
        submit_selectors = [
            "button[type='submit']",
            "input[type='submit']",
            "//button[contains(text(), 'Doğrula')]",
            "//button[contains(text(), 'Verify')]",
            "//button[contains(text(), 'Onayla')]",
            "//button[contains(text(), 'Continue')]",
            "//button[contains(text(), 'Devam')]",
            ".verify-btn",
            ".submit-btn",
            ".btn-primary",
            ".mat-raised-button"
        ]
        
        for selector in submit_selectors:
            try:
                if selector.startswith("//"):
                    elements = driver.find_elements(By.XPATH, selector)
                else:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                
                for button in elements:
                    if button.is_displayed() and button.is_enabled():
                        driver.execute_script("arguments[0].click();", button)
                        print(f"✅ Sekme {tab_number}: Submit butonu tıklandı")
                        return True
                        
            except Exception:
                continue
        
        return False
    
    def _manual_sms_input(self, driver, sms_input, tab_number):
        """Manuel SMS girişi için bekleme"""
        try:
            print(f"\n{'='*60}")
            print(f"🔴 SEKME {tab_number}: MANUEL SMS KODU GİRİŞİ GEREKİYOR!")
            print(f"📱 Telefon: {self.phone_number}")
            print(f"⏰ Lütfen telefonunuza gelen doğrulama kodunu girin")
            print(f"🖥️ Bu sekmeye odaklanın ve kodu manuel olarak girin")
            print(f"⌨️ Kod girildikten sonra Enter tuşuna basın veya doğrula butonuna tıklayın")
            print(f"{'='*60}")
            
            # Manuel giriş için bekleme
            start_time = time.time()
            
            while time.time() - start_time < Config.MANUAL_TIMEOUT:
                try:
                    # Input alanının değerini kontrol et
                    current_value = sms_input.get_attribute('value')
                    if current_value and len(current_value.strip()) >= 4:
                        print(f"✅ Sekme {tab_number}: Manuel kod girişi algılandı: {current_value}")
                        
                        # Otomatik submit deneme
                        time.sleep(1)
                        if self._submit_verification_form(driver, tab_number):
                            print(f"🎉 Sekme {tab_number}: Manuel SMS doğrulama tamamlandı!")
                            return True
                        else:
                            print(f"⚠️ Sekme {tab_number}: Lütfen doğrulama butonuna manuel tıklayın")
                            return True
                    
                    # URL değişikliği kontrolü
                    current_url = driver.current_url
                    if "dashboard" in current_url.lower() or "verification" not in current_url.lower():
                        print(f"🎉 Sekme {tab_number}: Sayfa değişikliği algılandı - doğrulama tamamlandı!")
                        return True
                    
                    time.sleep(2)
                    
                    # Kalan süreyi göster
                    remaining = int(Config.MANUAL_TIMEOUT - (time.time() - start_time))
                    if remaining % 30 == 0 and remaining > 0:
                        print(f"⏳ Kalan süre: {remaining} saniye")
                    
                except Exception:
                    time.sleep(2)
            
            print(f"⏰ Sekme {tab_number}: Manuel giriş zaman aşımı")
            return False
            
        except Exception as e:
            print(f"❌ Sekme {tab_number}: Manuel SMS giriş hatası: {str(e)}")
            return False
    
    def test_sms_gateway(self):
        """SMS Gateway bağlantısını test et"""
        try:
            response = requests.get(
                f"{self.gateway_url}/messages",
                auth=(self.username, self.password),
                timeout=10
            )
            
            if response.status_code == 200:
                print("✅ SMS Gateway: Aktif")
                return True
            else:
                print(f"⚠️ SMS Gateway: HTTP {response.status_code}")
                return False
                
        except Exception as e:
            print(f"⚠️ SMS Gateway: Bağlantı hatası - {str(e)}")
            return False