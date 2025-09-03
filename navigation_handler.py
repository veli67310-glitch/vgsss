# navigation_handler.py - Düzeltilmiş Navigasyon Handler
import time
import random
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import Config

class NavigationHandler:
    """Gelişmiş Sayfa navigasyon işleyici - 403 Bypass özellikleri"""
    
    def __init__(self):
        self.retry_count = 3
        self.base_delay = 2
        self.logger = logging.getLogger(__name__)
    
    def navigate_to_target_with_bypass(self, driver, tab_number):
        """403 bypass ile hedef siteye git - Silk Data sorunu düzeltmesi"""
        try:
            self.logger.info(f"Sekme {tab_number}: 403 Bypass ile hedef siteye navigasyon...")
            
            # Önce mevcut sayfa durumunu kontrol et
            current_url = driver.current_url.lower()
            self.logger.info(f"Sekme {tab_number}: Başlangıç URL: {current_url}")
            
            # Silk data veya boş sayfa kontrolü
            if any(keyword in current_url for keyword in ['data:', 'about:blank', 'edge://', 'chrome://', 'silk']):
                self.logger.info(f"Sekme {tab_number}: Boş sayfa/Edge başlangıç sayfası tespit edildi")
                
                # Önce Google'a git (referrer olarak)
                self.logger.info(f"Sekme {tab_number}: Önce Google'a yönlendirme...")
                try:
                    driver.get("https://www.google.com")
                    time.sleep(random.uniform(3, 6))
                    
                    # Google yüklendikten sonra kısa simülasyon
                    self._simulate_google_behavior(driver, tab_number)
                    
                except Exception as e:
                    self.logger.warning(f"Sekme {tab_number}: Google yönlendirme hatası: {str(e)}")
            
            # Method 1: Direct approach with improved handling
            success = self._improved_direct_navigation(driver, tab_number)
            if success:
                return True
            
            # Method 2: Multi-step approach
            success = self._multi_step_navigation(driver, tab_number)
            if success:
                return True
            
            # Method 3: Alternative URLs
            success = self._try_alternative_urls(driver, tab_number)
            
            return success
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Navigation hatası: {str(e)}")
            return False
    
    def _improved_direct_navigation(self, driver, tab_number):
        """Geliştirilmiş doğrudan navigasyon"""
        try:
            self.logger.info(f"Sekme {tab_number}: Geliştirilmiş doğrudan hedef URL'ye gidiş...")
            
            # İnsan benzeri beklemeler
            self._human_delay()
            
            # Hedef URL'ye git
            self.logger.info(f"Sekme {tab_number}: {Config.TARGET_URL} yükleniyor...")
            
            # Daha güvenli get metodu
            try:
                driver.get(Config.TARGET_URL)
            except Exception as nav_error:
                self.logger.warning(f"Sekme {tab_number}: İlk navigasyon denemesi başarısız: {str(nav_error)}")
                # Yeniden dene
                time.sleep(3)
                driver.get(Config.TARGET_URL)
            
            # Sayfa yüklenmesini bekle - iyileştirilmiş
            self.logger.info(f"Sekme {tab_number}: Sayfa yüklenmesi bekleniyor...")
            self._wait_for_page_load(driver, tab_number)
            
            # 403 kontrolü
            if self._check_403_error(driver):
                self.logger.warning(f"Sekme {tab_number}: 403 Forbidden tespit edildi")
                return False
            
            # Silk data kontrolü
            if self._check_silk_data_issue(driver, tab_number):
                return False
            
            # Başarılı yükleme kontrolü
            final_url = driver.current_url.lower()
            if "vfsglobal.com" in final_url:
                self.logger.info(f"Sekme {tab_number}: Doğrudan navigasyon başarılı!")
                self.logger.info(f"Sekme {tab_number}: Yüklenen URL: {driver.current_url}")
                return True
            else:
                self.logger.warning(f"Sekme {tab_number}: Beklenmeyen URL: {driver.current_url}")
                return False
            
        except Exception as e:
            self.logger.warning(f"Sekme {tab_number}: Doğrudan navigasyon hatası: {str(e)}")
            return False
    
    def _check_silk_data_issue(self, driver, tab_number):
        """Silk data sorunu kontrolü"""
        try:
            current_url = driver.current_url.lower()
            page_source = driver.page_source.lower()
            
            # Silk data indikatörleri
            silk_indicators = [
                'silk' in current_url,
                'data:' in current_url,
                'about:blank' in current_url,
                'edge://' in current_url,
                'silk data' in page_source,
                len(page_source) < 100  # Çok kısa sayfa
            ]
            
            if any(silk_indicators):
                self.logger.warning(f"Sekme {tab_number}: Silk data sorunu tespit edildi")
                
                # Düzeltme denemesi
                self.logger.info(f"Sekme {tab_number}: Silk data sorunu düzeltiliyor...")
                
                # Window focus
                driver.execute_script("window.focus();")
                time.sleep(1)
                
                # Sayfayı yenile
                driver.refresh()
                time.sleep(random.uniform(3, 6))
                
                # Yeniden hedef URL'ye git
                driver.get(Config.TARGET_URL)
                self._wait_for_page_load(driver, tab_number)
                
                # Kontrol et
                new_url = driver.current_url.lower()
                if "vfsglobal.com" in new_url:
                    self.logger.info(f"Sekme {tab_number}: Silk data sorunu düzeltildi!")
                    return False
                else:
                    self.logger.error(f"Sekme {tab_number}: Silk data sorunu düzeltilemedi")
                    return True
            
            return False
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Silk data kontrolü hatası: {str(e)}")
            return False
    
    def _wait_for_page_load(self, driver, tab_number, timeout=30):
        """Sayfa yüklenmesini bekle - iyileştirilmiş"""
        try:
            self.logger.info(f"Sekme {tab_number}: Sayfa yüklenmesi kontrol ediliyor...")
            
            # JavaScript ile sayfa yüklenmesini kontrol et
            wait_count = 0
            max_waits = timeout // 2
            
            while wait_count < max_waits:
                try:
                    # Sayfa durumunu kontrol et
                    ready_state = driver.execute_script("return document.readyState")
                    current_url = driver.current_url
                    
                    self.logger.debug(f"Sekme {tab_number}: Ready state: {ready_state}, URL: {current_url}")
                    
                    # Sayfa yüklendi mi?
                    if ready_state == "complete":
                        # URL doğru mu?
                        if "vfsglobal.com" in current_url.lower():
                            self.logger.info(f"Sekme {tab_number}: Sayfa başarıyla yüklendi")
                            return True
                        elif any(keyword in current_url.lower() for keyword in ['data:', 'about:blank', 'edge://']):
                            self.logger.warning(f"Sekme {tab_number}: Boş sayfa tespit edildi, yeniden yükleniyor...")
                            driver.get(Config.TARGET_URL)
                    
                    time.sleep(2)
                    wait_count += 1
                    
                except Exception as js_error:
                    self.logger.warning(f"Sekme {tab_number}: JavaScript kontrolü hatası: {str(js_error)}")
                    time.sleep(2)
                    wait_count += 1
            
            # Timeout durumu
            self.logger.warning(f"Sekme {tab_number}: Sayfa yükleme timeout")
            return False
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Sayfa yükleme bekleme hatası: {str(e)}")
            return False
    
    def _simulate_google_behavior(self, driver, tab_number):
        """Google'da kısa simülasyon"""
        try:
            self.logger.info(f"Sekme {tab_number}: Google davranış simülasyonu...")
            
            # Sayfa yüklenmesini bekle
            time.sleep(random.uniform(2, 4))
            
            # Kısa scroll
            driver.execute_script("window.scrollTo(0, 200);")
            time.sleep(random.uniform(1, 2))
            driver.execute_script("window.scrollTo(0, 0);")
            
            # Mouse hareketi
            driver.execute_script("""
                let event = new MouseEvent('mousemove', {
                    clientX: Math.random() * 800,
                    clientY: Math.random() * 600,
                    bubbles: true
                });
                document.dispatchEvent(event);
            """)
            
            # Google'da kalma süresi
            time.sleep(random.uniform(2, 4))
            
        except Exception as e:
            self.logger.warning(f"Sekme {tab_number}: Google simülasyon hatası: {str(e)}")
    
    def _multi_step_navigation(self, driver, tab_number):
        """Çok adımlı navigasyon"""
        try:
            self.logger.info(f"Sekme {tab_number}: Çok adımlı navigasyon başlatılıyor...")
            
            # VFS Global ana sayfasından başla
            steps = [
                "https://www.vfsglobal.com",
                "https://www.vfsglobal.com/turkey",
                Config.TARGET_URL
            ]
            
            for i, url in enumerate(steps):
                self.logger.info(f"Sekme {tab_number}: Adım {i+1}/{len(steps)} - {url}")
                
                try:
                    driver.get(url)
                    
                    # Her adımda sayfa yüklenmesini bekle
                    if not self._wait_for_page_load(driver, tab_number, 15):
                        self.logger.warning(f"Sekme {tab_number}: Adım {i+1} yükleme başarısız")
                        continue
                    
                    # İnsan benzeri davranış
                    self._simulate_page_interaction(driver, tab_number)
                    
                    # Adımlar arası bekleme
                    delay = random.uniform(3, 8) if i < len(steps)-1 else random.uniform(2, 4)
                    time.sleep(delay)
                    
                    # Son adımda kontrol
                    if i == len(steps)-1:
                        if not self._check_403_error(driver) and not self._check_silk_data_issue(driver, tab_number):
                            self.logger.info(f"Sekme {tab_number}: Multi-step navigasyon başarılı!")
                            return True
                        
                except Exception as step_error:
                    self.logger.warning(f"Sekme {tab_number}: Adım {i+1} hatası: {str(step_error)}")
                    continue
            
            return False
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Multi-step navigasyon hatası: {str(e)}")
            return False
    
    def _try_alternative_urls(self, driver, tab_number):
        """Alternatif URL'leri dene"""
        try:
            self.logger.info(f"Sekme {tab_number}: Alternatif URL'ler deneniyor...")
            
            # Alternatif URL'ler
            alternative_urls = [
                "https://visa.vfsglobal.com/tur/tr/bgr",
                "https://visa.vfsglobal.com/tur/tr/bgr/login",
                "https://global.vfsglobal.com/tur/tr/bgr/login",
                Config.TARGET_URL
            ]
            
            for url in alternative_urls:
                try:
                    self.logger.info(f"Sekme {tab_number}: Alternatif URL deneniyor: {url}")
                    
                    self._human_delay()
                    driver.get(url)
                    
                    if self._wait_for_page_load(driver, tab_number, 15):
                        if not self._check_403_error(driver) and not self._check_silk_data_issue(driver, tab_number):
                            self.logger.info(f"Sekme {tab_number}: Alternatif URL başarılı: {url}")
                            
                            # Eğer login sayfasında değilsek, login'e git
                            if "login" not in driver.current_url.lower():
                                self._navigate_to_login(driver, tab_number)
                            
                            return True
                            
                except Exception as url_error:
                    self.logger.warning(f"Sekme {tab_number}: URL {url} hatası: {str(url_error)}")
                    continue
            
            self.logger.error(f"Sekme {tab_number}: Tüm alternatif URL'ler başarısız")
            return False
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Alternative URL hatası: {str(e)}")
            return False
    
    def _navigate_to_login(self, driver, tab_number):
        """Login sayfasına yönlendirme"""
        try:
            # Login butonu veya linkini ara
            login_selectors = [
                "a[href*='login']",
                "button[data-action='login']",
                ".login-btn",
                "#loginBtn",
                "//a[contains(text(), 'Login')]",
                "//a[contains(text(), 'Giriş')]",
                "//button[contains(text(), 'Login')]"
            ]
            
            for selector in login_selectors:
                try:
                    if selector.startswith("//"):
                        elements = driver.find_elements(By.XPATH, selector)
                    else:
                        elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            driver.execute_script("arguments[0].click();", element)
                            self.logger.info(f"Sekme {tab_number}: Login linkine tıklandı")
                            time.sleep(random.uniform(3, 6))
                            return True
                except Exception:
                    continue
            
            # Manuel URL ile dene
            if "login" not in driver.current_url:
                login_url = Config.TARGET_URL
                driver.get(login_url)
                time.sleep(random.uniform(3, 6))
                
        except Exception as e:
            self.logger.warning(f"Sekme {tab_number}: Login yönlendirme hatası: {str(e)}")
    
    def _check_403_error(self, driver):
        """403 hata kontrolü"""
        try:
            current_url = driver.current_url.lower()
            page_source = driver.page_source.lower()
            
            # URL-based check
            error_indicators = [
                "403", "forbidden", "access-denied", "not-authorized",
                "blocked", "error"
            ]
            
            if any(indicator in current_url for indicator in error_indicators):
                return True
            
            # Content-based check
            content_indicators = [
                "403", "forbidden", "access denied", "not authorized",
                "blocked", "error 403", "yasaklı", "erişim reddedildi"
            ]
            
            if any(indicator in page_source for indicator in content_indicators):
                return True
            
            return False
            
        except Exception:
            return False
    
    def _simulate_page_interaction(self, driver, tab_number):
        """Sayfa etkileşimi simülasyonu"""
        try:
            # Scroll aktivitesi
            scroll_positions = [0, 300, 150, 0]
            for pos in scroll_positions:
                driver.execute_script(f"window.scrollTo(0, {pos});")
                time.sleep(random.uniform(0.5, 1.5))
            
            # Mouse aktivitesi
            for _ in range(random.randint(1, 3)):
                x = random.randint(100, 1000)
                y = random.randint(100, 600)
                driver.execute_script(f"""
                    let event = new MouseEvent('mousemove', {{
                        clientX: {x},
                        clientY: {y},
                        bubbles: true
                    }});
                    document.dispatchEvent(event);
                """)
                time.sleep(random.uniform(0.3, 0.7))
                
        except Exception as e:
            self.logger.warning(f"Sayfa etkileşimi simülasyonu hatası: {str(e)}")
    
    def _human_delay(self):
        """İnsan benzeri gecikme"""
        delay = random.uniform(1, 4)
        time.sleep(delay)
    
    def login_to_site(self, driver, tab_number):
        """Site giriş işlemi"""
        try:
            self.logger.info(f"Sekme {tab_number}: Giriş işlemi başlatılıyor...")
            
            # Önce sayfanın düzgün yüklendiğinden emin ol
            if self._check_403_error(driver):
                self.logger.error(f"Sekme {tab_number}: Giriş sayfasında 403 hatası tespit edildi")
                return False
            
            if self._check_silk_data_issue(driver, tab_number):
                self.logger.error(f"Sekme {tab_number}: Giriş sayfasında silk data sorunu")
                return False
            
            # Sayfa yüklenmesini bekle
            self._human_delay()
            time.sleep(random.uniform(2, 5))
            
            # Email alanını doldur
            email_success = self._fill_login_field(driver, "email", Config.EMAIL, tab_number)
            if not email_success:
                self.logger.error(f"Sekme {tab_number}: Email alanı bulunamadı")
                return False
            
            # Şifre alanını doldur
            password_success = self._fill_login_field(driver, "password", Config.PASSWORD, tab_number)
            if not password_success:
                self.logger.error(f"Sekme {tab_number}: Şifre alanı bulunamadı")
                return False
            
            # İnsan benzeri bekleme
            self._human_delay()
            
            # Login butonuna tıkla
            login_success = self._click_login_button(driver, tab_number)
            if not login_success:
                self.logger.error(f"Sekme {tab_number}: Login butonu bulunamadı")
                return False
            
            self.logger.info(f"Sekme {tab_number}: Giriş bilgileri gönderildi")
            return True
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Giriş işlemi hatası: {str(e)}")
            return False
    
    def _fill_login_field(self, driver, field_type, value, tab_number):
        """Login alanlarını doldur"""
        try:
            if field_type == "email":
                selectors = Config.EMAIL_SELECTORS
                label = "Email"
            else:  # password
                selectors = Config.PASSWORD_SELECTORS
                label = "Şifre"
            
            # Alanı bulmak için daha fazla zaman ver
            for attempt in range(3):
                for selector in selectors:
                    try:
                        elements = driver.find_elements(By.CSS_SELECTOR, selector)
                        for field in elements:
                            if field.is_displayed() and field.is_enabled():
                                # İnsan benzeri alan doldurma
                                self._human_type_enhanced(field, value, driver)
                                self.logger.info(f"Sekme {tab_number}: {label} alanı dolduruldu")
                                return True
                    except Exception:
                        continue
                
                # Deneme arasında bekle
                if attempt < 2:
                    time.sleep(random.uniform(2, 4))
            
            self.logger.error(f"Sekme {tab_number}: {label} alanı bulunamadı")
            return False
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: {field_type} doldurma hatası: {str(e)}")
            return False
    
    def _human_type_enhanced(self, element, text, driver):
        """Gelişmiş insan benzeri yazma"""
        try:
            # Alana odaklan
            driver.execute_script("arguments[0].focus();", element)
            time.sleep(random.uniform(0.5, 1.0))
            
            # Alanı temizle
            element.clear()
            time.sleep(random.uniform(0.3, 0.8))
            
            # Karakterleri tek tek yaz
            for i, char in enumerate(text):
                element.send_keys(char)
                
                # Rastgele yazma hızı
                if i % 3 == 0:  # Her 3 karakterde bir duraksama
                    delay = random.uniform(0.1, 0.3)
                else:
                    delay = random.uniform(0.05, 0.15)
                
                time.sleep(delay)
            
            # Yazma sonrası bekleme
            time.sleep(random.uniform(0.5, 1.5))
            
        except Exception:
            # Fallback - basit yazma
            element.clear()
            time.sleep(0.5)
            element.send_keys(text)
    
    def _click_login_button(self, driver, tab_number):
        """Login butonuna tıkla"""
        try:
            # Buton aramak için daha fazla zaman ver
            for attempt in range(3):
                for selector in Config.LOGIN_BUTTON_SELECTORS:
                    try:
                        if selector.startswith("//"):
                            elements = driver.find_elements(By.XPATH, selector)
                        else:
                            elements = driver.find_elements(By.CSS_SELECTOR, selector)
                        
                        for button in elements:
                            if button.is_displayed() and button.is_enabled():
                                # İnsan benzeri tıklama
                                self._human_click_enhanced(button, driver)
                                self.logger.info(f"Sekme {tab_number}: Login butonuna tıklandı")
                                return True
                    except Exception:
                        continue
                
                # Deneme arasında bekle
                if attempt < 2:
                    time.sleep(random.uniform(1, 3))
            
            self.logger.error(f"Sekme {tab_number}: Login butonu bulunamadı")
            return False
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Login butonu hatası: {str(e)}")
            return False
    
    def _human_click_enhanced(self, element, driver):
        """Gelişmiş insan benzeri tıklama"""
        try:
            # Elementi görünür hale getir
            driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
            time.sleep(random.uniform(0.5, 1.2))
            
            # Mouse over simülasyonu
            driver.execute_script("""
                arguments[0].dispatchEvent(new MouseEvent('mouseover', {
                    bubbles: true,
                    cancelable: true,
                    view: window
                }));
            """, element)
            time.sleep(random.uniform(0.2, 0.8))
            
            # Tıklama
            driver.execute_script("""
                arguments[0].dispatchEvent(new MouseEvent('click', {
                    bubbles: true,
                    cancelable: true,
                    view: window
                }));
            """, element)
            
            time.sleep(random.uniform(0.5, 1.0))
            
        except Exception:
            # Fallback
            try:
                driver.execute_script("arguments[0].click();", element)
            except:
                element.click()
    
    def check_page_status(self, driver, tab_number):
        """Sayfa durumu kontrolü - Ödeme sayfası tespiti eklendi"""
        try:
            current_url = driver.current_url.lower()
            
            # 403 hata kontrolü önce
            if self._check_403_error(driver):
                self.logger.warning(f"Sekme {tab_number}: 403 Forbidden tespit edildi")
                return "error_403"
            
            # Silk data kontrolü
            if self._check_silk_data_issue(driver, tab_number):
                self.logger.warning(f"Sekme {tab_number}: Silk data sorunu tespit edildi")
                return "silk_data_error"
            
            page_content = driver.page_source.lower()
            page_title = driver.title.lower() if driver.title else ""
        
            # ÖDEME SAYFASI KONTROLÜ - Öncelikli
            payment_url_indicators = [
            'payment' in current_url,
            'checkout' in current_url,
            'billing' in current_url,
            'pay' in current_url,
            'ödeme' in current_url,
            'odeme' in current_url,
            'card' in current_url,
            'kart' in current_url
            ]
            
            payment_content_indicators = [
            'payment' in page_content,
            'checkout' in page_content,
            'ödeme' in page_content,
            'odeme' in page_content,
            'card number' in page_content,
            'kart numarası' in page_content,
            'kart numarasi' in page_content,
            'credit card' in page_content,
            'kredi kartı' in page_content,
            'kredi karti' in page_content,
            'expiry date' in page_content,
            'son kullanma' in page_content,
            'cvv' in page_content,
            'cvc' in page_content,
            'güvenlik kodu' in page_content,
            'security code' in page_content,
            'total amount' in page_content,
            'toplam tutar' in page_content,
            'amount to pay' in page_content,
            'ödenecek tutar' in page_content,
            'visa' in page_content,
            'mastercard' in page_content,
            'american express' in page_content,
            'paypal' in page_content,
            'pay now' in page_content,
            'şimdi öde' in page_content,
            'complete payment' in page_content,
            'ödemeyi tamamla' in page_content,
            'billing address' in page_content,
            'fatura adresi' in page_content
            ]
            
            payment_title_indicators = [
            'payment' in page_title,
            'checkout' in page_title,
            'ödeme' in page_title,
            'billing' in page_title
            ]
            
            # Ödeme sayfası tespiti
            if (any(payment_url_indicators) or 
                len([i for i in payment_content_indicators if i]) >= 2 or  # En az 2 gösterge
                any(payment_title_indicators)):
                
                self.logger.info(f"Sekme {tab_number}: Ödeme sayfası tespit edildi!")
                return "payment"
            
            # Ödeme onay/başarı sayfası kontrolü
            success_indicators = [
            'success' in current_url,
            'confirmation' in current_url,
            'complete' in current_url,
            'thank you' in current_url,
            'basarili' in current_url,
            'başarılı' in current_url,
            'onay' in current_url,
            
            'payment successful' in page_content,
            'ödeme başarılı' in page_content,
            'odeme basarili' in page_content,
            'payment completed' in page_content,
            'ödeme tamamlandı' in page_content,
            'transaction completed' in page_content,
            'işlem tamamlandı' in page_content,
            'confirmation number' in page_content,
            'onay numarası' in page_content,
            'receipt' in page_content,
            'makbuz' in page_content,
            'thank you for your payment' in page_content,
            'ödemeniz için teşekkürler' in page_content
            ]
            
            if any(success_indicators):
                self.logger.info(f"Sekme {tab_number}: Ödeme başarı sayfası tespit edildi!")
                return "payment_success"
            
            # SMS doğrulama sayfası mı?
            sms_indicators = [
            'verification' in current_url,
            'verify' in current_url,
            'otp' in current_url,
            'sms' in page_content,
            'verification code' in page_content,
            'doğrulama kodu' in page_content,
            'dogrulama kodu' in page_content
            ]
            
            if any(sms_indicators):
                return "sms_verification"
            
            # Dashboard sayfası mı?
            if "dashboard" in current_url or "dashboard" in page_content:
                return "dashboard"
            
            # Login sayfası mı?
            if "login" in current_url:
                return "login"
            
            # Başvuru detayları sayfası mı?
            if "application" in current_url or "detail" in current_url:
                return "application_details"
            
            # Kişisel bilgiler sayfası mı?
            if "personal" in current_url or "information" in current_url:
                return "personal_info"
            
            # Randevu seçimi sayfası mı?
            appointment_indicators = [
            'appointment' in current_url,
            'randevu' in current_url,
            'booking' in current_url,
            'calendar' in page_content,
            'takvim' in page_content,
            'available slots' in page_content,
            'müsait saatler' in page_content,
            'select date' in page_content,
            'tarih seçin' in page_content
            ]
            
            if any(appointment_indicators):
                return "appointment_selection"
            
            return "unknown"
        
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Sayfa durum kontrolü hatası: {str(e)}")
            return "error"
    
    def handle_dashboard_navigation(self, driver, tab_number):
        """Dashboard navigasyonu"""
        try:
            self.logger.info(f"Sekme {tab_number}: Dashboard sayfası işleniyor...")
            
            # Sayfa yüklenmesini bekle
            time.sleep(random.uniform(3, 6))
            
            # Silk data kontrolü
            if self._check_silk_data_issue(driver, tab_number):
                return False
            
            current_url = driver.current_url
            self.logger.info(f"Sekme {tab_number}: Dashboard URL: {current_url}")
            
            # Rezervasyon butonunu bul ve tıkla
            # Bu kısım dashboard'a özgü olarak genişletilebilir
            
            return True
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Dashboard navigasyon hatası: {str(e)}")
            return False
