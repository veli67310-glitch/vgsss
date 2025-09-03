# anti_detection_form.py - Düzeltilmiş Anti-Detection Form Doldurma Modülü
import time
import random
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

try:
    from enhanced_config import GelismisConfig as Config
except ImportError:
    from config import Config

class FormFiller:
    """Anti-Detection Form doldurma işleyici sınıfı"""
    
    def __init__(self):
        self.person_data = Config.PERSON_DATA
        self.logger = logging.getLogger(__name__)
    
    def human_wait(self, min_seconds=1, max_seconds=3):
        """İnsan benzeri rastgele bekleme"""
        wait_time = random.uniform(min_seconds, max_seconds)
        time.sleep(wait_time)
        return wait_time
    
    def human_type(self, element, text, driver):
        """Anti-Detection insan benzeri yazma simülasyonu"""
        try:
            # Önce elementi focus et
            try:
                ActionChains(driver).move_to_element(element).click().perform()
                self.human_wait(0.2, 0.5)
            except Exception:
                element.click()
                time.sleep(0.3)
            
            # Alanı temizle
            element.clear()
            self.human_wait(0.3, 0.8)
            
            # Yazma hızını randomize et
            typing_speeds = ['slow', 'medium', 'fast']
            speed = random.choice(typing_speeds)
            
            if speed == 'slow':
                base_delay = 0.15
                variation = 0.1
            elif speed == 'medium':
                base_delay = 0.08
                variation = 0.08
            else:  # fast
                base_delay = 0.04
                variation = 0.05
            
            # Karakterleri tek tek yaz
            for i, char in enumerate(text):
                element.send_keys(char)
                
                # Her karakter arası rastgele bekleme
                delay = random.uniform(base_delay, base_delay + variation)
                time.sleep(delay)
                
                # Bazen duraksama (gerçek yazma davranışı)
                if i > 0 and random.random() < 0.12:  # %12 ihtimal
                    pause_time = random.uniform(0.3, 0.9)
                    time.sleep(pause_time)
                
                # Nadir typo simülasyonu
                if i > 2 and random.random() < 0.03:  # %3 ihtimal
                    # Yanlış karakter yaz sonra düzelt
                    wrong_char = random.choice('abcdefghijklmnopqrstuvwxyz')
                    element.send_keys(wrong_char)
                    time.sleep(random.uniform(0.1, 0.4))
                    element.send_keys(Keys.BACKSPACE)  # Backspace
                    time.sleep(random.uniform(0.1, 0.3))
                    element.send_keys(char)  # Doğru karakteri yaz
            
            # Yazma tamamlandıktan sonra kısa bekle
            self.human_wait(0.3, 0.8)
            
        except Exception as e:
            # Hata durumunda basit yazma
            try:
                element.clear()
                time.sleep(0.5)
                element.send_keys(text)
            except Exception as inner_e:
                self.logger.error(f"Human typing error: {str(inner_e)}")
    
    def human_click(self, driver, element):
        """Anti-Detection insan benzeri tıklama"""
        try:
            # Elementi görünür hale getir
            driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
            self.human_wait(0.5, 1.2)
            
            # Mouse over simülasyonu
            try:
                ActionChains(driver).move_to_element(element).perform()
                self.human_wait(0.3, 0.7)
            except Exception:
                pass
            
            # Tıklama öncesi mouse hareketi
            driver.execute_script("""
                let rect = arguments[0].getBoundingClientRect();
                let event = new MouseEvent('mousemove', {
                    clientX: rect.left + Math.random() * rect.width,
                    clientY: rect.top + Math.random() * rect.height,
                    bubbles: true
                });
                document.dispatchEvent(event);
            """, element)
            
            self.human_wait(0.1, 0.4)
            
            # İnsan benzeri tıklama (mouse down -> up -> click)
            driver.execute_script("""
                let rect = arguments[0].getBoundingClientRect();
                let x = rect.left + rect.width/2;
                let y = rect.top + rect.height/2;
                
                arguments[0].dispatchEvent(new MouseEvent('mousedown', {
                    clientX: x, clientY: y, bubbles: true
                }));
                
                setTimeout(() => {
                    arguments[0].dispatchEvent(new MouseEvent('mouseup', {
                        clientX: x, clientY: y, bubbles: true
                    }));
                    arguments[0].dispatchEvent(new MouseEvent('click', {
                        clientX: x, clientY: y, bubbles: true
                    }));
                }, Math.random() * 100 + 50);
            """, element)
            
            self.human_wait(0.3, 0.8)
            return True
            
        except Exception as e:
            # Fallback
            try:
                driver.execute_script("arguments[0].click();", element)
                time.sleep(0.5)
                return True
            except Exception as inner_e:
                self.logger.error(f"Human click error: {str(inner_e)}")
                return False
    
    def handle_application_details(self, driver, tab_number):
        """Anti-Detection Başvuru detayları formunu doldur"""
        try:
            self.logger.info(f"Sekme {tab_number}: Anti-Detection başvuru detayları sayfası işleniyor...")
            
            # Sayfa yüklenmesini bekle ve insan davranışı simülasyonu
            self.human_wait(3, 6)
            self._simulate_page_exploration(driver, tab_number)
            
            current_url = driver.current_url
            self.logger.info(f"Sekme {tab_number}: Mevcut URL: {current_url}")
            
            wait = WebDriverWait(driver, 20)
            
            # 1. Uygulama Merkezi Seçimi
            self.logger.info(f"Sekme {tab_number}: Uygulama merkezi seçiliyor...")
            success1 = self._select_application_center(driver, tab_number, wait)
            
            # Seçim sonrası insan davranışı
            if success1:
                self.human_wait(2, 4)
                self._simulate_post_selection_behavior(driver)
            
            # 2. Başvuru Kategorisi Seçimi
            self.logger.info(f"Sekme {tab_number}: Başvuru kategorisi seçiliyor...")
            success2 = self._select_application_category(driver, tab_number, wait)
            
            if success2:
                self.human_wait(2, 4)
                self._simulate_post_selection_behavior(driver)
            
            # 3. Alt Kategori Seçimi
            self.logger.info(f"Sekme {tab_number}: Alt kategori seçiliyor...")
            success3 = self._select_subcategory(driver, tab_number, wait)
            
            if success3:
                self.human_wait(2, 4)
                self._simulate_post_selection_behavior(driver)
            
            # 4. Devam Et Butonu
            self.logger.info(f"Sekme {tab_number}: Devam butonu tıklanıyor...")
            success4 = self._click_continue_button(driver, tab_number, wait)
            
            # Sonuç değerlendirmesi
            success_count = sum([success1, success2, success3, success4])
            self.logger.info(f"Sekme {tab_number}: {success_count}/4 anti-detection işlem tamamlandı")
            
            if success_count > 0:
                self.logger.info(f"Sekme {tab_number}: Başvuru detayları anti-detection ile işlendi")
                return True
            else:
                self.logger.warning(f"Sekme {tab_number}: Başvuru detayları manuel müdahale gerektirebilir")
                return True
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Uyruk seçimi hatası: {str(e)}")
            return False
    
    def _click_personal_continue_button(self, driver, tab_number):
        """Anti-Detection Kişisel bilgiler devam butonu"""
        try:
            self.human_wait(1, 3)
            
            continue_selectors = [
                "button[type='submit']",
                ".continue-btn",
                ".save-btn",
                ".next-btn"
            ]
            
            continue_xpaths = [
                "//button[contains(text(), 'Devam')]",
                "//button[contains(text(), 'Continue')]",
                "//button[contains(text(), 'İleri')]",
                "//button[contains(text(), 'Next')]",
                "//button[contains(text(), 'Kaydet')]",
                "//button[contains(text(), 'Save')]"
            ]
            
            button = self._find_element_by_selectors(driver, continue_selectors, continue_xpaths)
            
            if button:
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", button)
                self.human_wait(1, 2)
                
                if self.human_click(driver, button):
                    self.logger.info(f"Sekme {tab_number}: Kişisel bilgiler devam butonu anti-detection ile tıklandı!")
                    self.human_wait(3, 6)
                    return True
                else:
                    self.logger.error(f"Sekme {tab_number}: Devam butonu tıklama başarısız")
                    return False
            else:
                self.logger.warning(f"Sekme {tab_number}: Devam butonu bulunamadı")
                return False
                
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Devam butonu hatası: {str(e)}")
            return False
    
    def _find_element_by_selectors(self, driver, css_selectors=None, xpath_selectors=None):
        """CSS ve XPath selector'larla element bul"""
        # CSS selectors
        if css_selectors:
            for selector in css_selectors:
                try:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            return element
                except Exception:
                    continue
        
        # XPath selectors
        if xpath_selectors:
            for xpath in xpath_selectors:
                try:
                    elements = driver.find_elements(By.XPATH, xpath)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            return element
                except Exception:
                    continue
        
        return None
    
    def _convert_date_format(self, date_str, format_type):
        """Tarih formatını dönüştür"""
        try:
            if format_type == 'html5':
                # DD/MM/YYYY -> YYYY-MM-DD
                parts = date_str.split('/')
                if len(parts) == 3:
                    return f"{parts[2]}-{parts[1].zfill(2)}-{parts[0].zfill(2)}"
            return date_str
        except Exception:
            return date_str
    
    def _simulate_page_exploration(self, driver, tab_number):
        """Anti-Detection sayfa keşfi simülasyonu"""
        try:
            # Çeşitli scroll hareketleri
            scroll_actions = [
                "window.scrollTo(0, 250);",
                "window.scrollTo(0, 500);",
                "window.scrollTo(0, 150);",
                "window.scrollTo(0, 0);"
            ]
            
            for action in scroll_actions:
                driver.execute_script(action)
                self.human_wait(0.8, 2.2)
            
            # Mouse hareketleri
            for _ in range(3):
                driver.execute_script("""
                    let event = new MouseEvent('mousemove', {
                        clientX: Math.random() * window.innerWidth * 0.9,
                        clientY: Math.random() * window.innerHeight * 0.9,
                        bubbles: true
                    });
                    document.dispatchEvent(event);
                """)
                self.human_wait(0.3, 0.8)
                
        except Exception as e:
            self.logger.warning(f"Sayfa keşif simülasyonu hatası: {str(e)}")
    
    def _simulate_post_selection_behavior(self, driver):
        """Seçim sonrası insan davranışı simülasyonu"""
        try:
            # Kısa bekle
            self.human_wait(0.5, 1.2)
            
            # Mouse hareketi
            driver.execute_script("""
                let event = new MouseEvent('mousemove', {
                    clientX: Math.random() * window.innerWidth * 0.7,
                    clientY: Math.random() * window.innerHeight * 0.7,
                    bubbles: true
                });
                document.dispatchEvent(event);
            """)
            
        except Exception as e:
            self.logger.warning(f"Seçim sonrası davranış simülasyonu hatası: {str(e)}")
    
    def _simulate_field_completion_behavior(self, driver):
        """Alan doldurma sonrası davranış simülasyonu"""
        try:
            # Rastgele aktivite
            activities = [
                lambda: driver.execute_script("window.scrollBy(0, 30);"),
                lambda: driver.execute_script("window.scrollBy(0, -20);"),
                lambda: driver.execute_script("""
                    let event = new MouseEvent('mousemove', {
                        clientX: Math.random() * window.innerWidth * 0.6,
                        clientY: Math.random() * window.innerHeight * 0.6,
                        bubbles: true
                    });
                    document.dispatchEvent(event);
                """)
            ]
            
            if random.random() < 0.7:  # %70 ihtimal
                activity = random.choice(activities)
                activity()
                self.human_wait(0.2, 0.6)
                
        except Exception as e:
            self.logger.warning(f"Alan tamamlama davranışı simülasyonu hatası: {str(e)}")
    
    def _simulate_form_review_behavior(self, driver, tab_number):
        """Form gözden geçirme davranışı simülasyonu"""
        try:
            self.logger.info(f"Sekme {tab_number}: Form gözden geçirme simülasyonu...")
            
            # Formu yukarıdan aşağı incele
            review_scrolls = [0, 200, 400, 300, 100, 0]
            
            for scroll_pos in review_scrolls:
                driver.execute_script(f"window.scrollTo(0, {scroll_pos});")
                self.human_wait(1, 2.5)
                
                # Mouse hareketi ekle
                driver.execute_script("""
                    let event = new MouseEvent('mousemove', {
                        clientX: Math.random() * window.innerWidth * 0.8,
                        clientY: Math.random() * window.innerHeight * 0.8,
                        bubbles: true
                    });
                    document.dispatchEvent(event);
                """)
                
        except Exception as e:
            self.logger.warning(f"Form gözden geçirme simülasyonu hatası: {str(e)}").logger.error(f"Sekme {tab_number}: Başvuru detayları genel hatası: {str(e)}")
            return False
    
    def handle_personal_information(self, driver, tab_number):
        """Anti-Detection Kişisel bilgiler formunu doldur"""
        try:
            self.logger.info(f"Sekme {tab_number}: Anti-Detection kişisel bilgiler sayfası işleniyor...")
            
            # Sayfa yüklenmesini bekle ve keşif simülasyonu
            self.human_wait(3, 6)
            self._simulate_page_exploration(driver, tab_number)
            
            # Kişi bilgisini al (sekme numarasına göre)
            person_index = (tab_number - 1) % len(self.person_data)
            person = self.person_data[person_index]
            
            self.logger.info(f"Sekme {tab_number}: {person['first_name']} {person['last_name']} bilgileri anti-detection ile dolduruluyor...")
            
            # Form alanlarını doldur
            success_count = 0
            
            # Her alan için deneme
            fields = [
                ("firstName", person['first_name'], "Ad"),
                ("lastName", person['last_name'], "Soyad"),
                ("passport", person['passport_number'], "Pasaport"),
                ("birthDate", person['birth_date'], "Doğum Tarihi"),
                ("passportExpiry", person['passport_expiry'], "Pasaport Bitiş"),
                ("email", person['email'], "Email"),
                ("phone", person['phone'], "Telefon")
            ]
            
            for field_type, value, label in fields:
                self.logger.info(f"Sekme {tab_number}: {label} alanı dolduruluyor...")
                if self._fill_form_field(driver, field_type, value, label, tab_number):
                    success_count += 1
                    # Her alan sonrası insan davranışı
                    self.human_wait(1, 2)
                    self._simulate_field_completion_behavior(driver)
            
            # Uyruk seçimi
            self.logger.info(f"Sekme {tab_number}: Uyruk seçiliyor...")
            if self._select_nationality(driver, person['nationality'], tab_number):
                success_count += 1
                self.human_wait(1, 2)
                self._simulate_post_selection_behavior(driver)
            
            self.logger.info(f"Sekme {tab_number}: {success_count}/8 alan anti-detection ile dolduruldu")
            
            # Form tamamlama öncesi final keşif
            self._simulate_form_review_behavior(driver, tab_number)
            
            # Devam butonuna tıkla
            self.logger.info(f"Sekme {tab_number}: Devam butonu anti-detection ile tıklanıyor...")
            if self._click_personal_continue_button(driver, tab_number):
                success_count += 1
            
            if success_count > 0:
                self.logger.info(f"Sekme {tab_number}: Kişisel bilgiler anti-detection ile işlendi")
                return True
            else:
                self.logger.warning(f"Sekme {tab_number}: Kişisel bilgiler manuel müdahale gerektirebilir")
                return False
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Kişisel bilgiler genel hatası: {str(e)}")
            return False
    
    def _select_application_center(self, driver, tab_number, wait):
        """Anti-Detection Uygulama merkezi seçimi"""
        try:
            center_selectors = [
                "select[name*='center']",
                "select[name*='merkez']",
                "mat-select[aria-label*='merkez']",
                "mat-select[aria-label*='center']",
                ".mat-select-trigger",
                "[formcontrolname*='center']",
                "[formcontrolname*='merkez']",
                "select[name*='location']",
                "select[name*='office']"
            ]
            
            xpath_selectors = [
                "//div[contains(text(), 'Uygulama merkez')]/following-sibling::*//mat-select",
                "//label[contains(text(), 'merkez')]/following-sibling::*//select",
                "//label[contains(text(), 'center')]/following-sibling::*//select",
                "//label[contains(text(), 'location')]/following-sibling::*//select"
            ]
            
            center_dropdown = self._find_element_by_selectors(driver, center_selectors, xpath_selectors)
            
            if center_dropdown:
                # Anti-detection tıklama
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", center_dropdown)
                self.human_wait(1, 2)
                
                if self.human_click(driver, center_dropdown):
                    self.human_wait(2, 4)
                    
                    # CONSULATE GENERAL BULGARIA ISTANBUL seçeneğini ara
                    istanbul_xpaths = [
                        "//mat-option[contains(text(), 'CONSULATE GENERAL BULGARIA ISTANBUL')]",
                        "//option[contains(text(), 'CONSULATE GENERAL BULGARIA ISTANBUL')]",
                        "//li[contains(text(), 'CONSULATE GENERAL BULGARIA ISTANBUL')]",
                        "//div[contains(text(), 'CONSULATE GENERAL BULGARIA ISTANBUL')][@role='option']",
                        "//mat-option[contains(text(), 'ISTANBUL')]",
                        "//option[contains(text(), 'ISTANBUL')]",
                        "//mat-option[contains(text(), 'BULGARIA ISTANBUL')]",
                        "//option[contains(text(), 'BULGARIA ISTANBUL')]"
                    ]
                    
                    for xpath in istanbul_xpaths:
                        try:
                            option_elements = driver.find_elements(By.XPATH, xpath)
                            for option in option_elements:
                                if option.is_displayed():
                                    option_text = option.get_attribute('textContent').strip()
                                    if self.human_click(driver, option):
                                        self.logger.info(f"Sekme {tab_number}: Uygulama merkezi anti-detection ile seçildi: {option_text}")
                                        self.human_wait(1, 2)
                                        return True
                        except Exception:
                            continue
                    
                    self.logger.warning(f"Sekme {tab_number}: CONSULATE GENERAL BULGARIA ISTANBUL seçeneği bulunamadı")
                    return False
                else:
                    self.logger.error(f"Sekme {tab_number}: Dropdown tıklama başarısız")
                    return False
            else:
                self.logger.warning(f"Sekme {tab_number}: Merkez dropdown bulunamadı")
                return False
                
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Merkez seçimi hatası: {str(e)}")
            return False
    
    def _select_application_category(self, driver, tab_number, wait):
        """Anti-Detection Başvuru kategorisi seçimi"""
        try:
            self.human_wait(1, 3)
            
            category_selectors = [
                "select[name*='category']",
                "select[name*='kategori']",
                "mat-select[aria-label*='kategori']",
                "mat-select[aria-label*='category']",
                "[formcontrolname*='category']",
                "[formcontrolname*='kategori']"
            ]
            
            category_dropdown = self._find_element_by_selectors(driver, category_selectors)
            
            if category_dropdown:
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", category_dropdown)
                self.human_wait(1, 2)
                
                if self.human_click(driver, category_dropdown):
                    self.human_wait(2, 4)
                    
                    # D Visa seçeneğini ara
                    dvisa_xpaths = [
                        "//mat-option[contains(text(), 'D Visa')]",
                        "//option[contains(text(), 'D Visa')]",
                        "//li[contains(text(), 'D Visa')]",
                        "//div[contains(text(), 'D Visa')][@role='option']"
                    ]
                    
                    for xpath in dvisa_xpaths:
                        try:
                            option_elements = driver.find_elements(By.XPATH, xpath)
                            for option in option_elements:
                                if option.is_displayed():
                                    if self.human_click(driver, option):
                                        self.logger.info(f"Sekme {tab_number}: D Visa kategorisi anti-detection ile seçildi!")
                                        self.human_wait(1, 2)
                                        return True
                        except Exception:
                            continue
                    
                    self.logger.warning(f"Sekme {tab_number}: D Visa seçeneği bulunamadı")
                    return False
                else:
                    self.logger.error(f"Sekme {tab_number}: Kategori dropdown tıklama başarısız")
                    return False
            else:
                self.logger.warning(f"Sekme {tab_number}: Kategori dropdown bulunamadı")
                return False
                
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Kategori seçimi hatası: {str(e)}")
            return False
    
    def _select_subcategory(self, driver, tab_number, wait):
        """Anti-Detection Alt kategori seçimi"""
        try:
            self.human_wait(1, 3)
            
            subcategory_selectors = [
                "select[name*='subcategory']",
                "select[name*='alt']",
                "mat-select[aria-label*='Alt']",
                "mat-select[aria-label*='subcategory']",
                "[formcontrolname*='subcategory']",
                "[formcontrolname*='alt']"
            ]
            
            subcategory_dropdown = self._find_element_by_selectors(driver, subcategory_selectors)
            
            if subcategory_dropdown:
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", subcategory_dropdown)
                self.human_wait(1, 2)
                
                if self.human_click(driver, subcategory_dropdown):
                    self.human_wait(2, 4)
                    
                    # D-VISA seçeneğini ara
                    d_visa_xpaths = [
                        "//mat-option[contains(text(), 'D-VISA')]",
                        "//option[contains(text(), 'D-VISA')]",
                        "//li[contains(text(), 'D-VISA')]",
                        "//div[contains(text(), 'D-VISA')][@role='option']"
                    ]
                    
                    for xpath in d_visa_xpaths:
                        try:
                            option_elements = driver.find_elements(By.XPATH, xpath)
                            for option in option_elements:
                                if option.is_displayed():
                                    if self.human_click(driver, option):
                                        self.logger.info(f"Sekme {tab_number}: D-VISA alt kategorisi anti-detection ile seçildi!")
                                        self.human_wait(1, 2)
                                        return True
                        except Exception:
                            continue
                    
                    self.logger.warning(f"Sekme {tab_number}: D-VISA seçeneği bulunamadı")
                    return False
                else:
                    self.logger.error(f"Sekme {tab_number}: Alt kategori dropdown tıklama başarısız")
                    return False
            else:
                self.logger.warning(f"Sekme {tab_number}: Alt kategori dropdown bulunamadı")
                return False
                
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Alt kategori seçimi hatası: {str(e)}")
            return False
    
    def _click_continue_button(self, driver, tab_number, wait):
        """Anti-Detection Başvuru detayları devam butonu"""
        try:
            self.human_wait(1, 3)
            
            continue_selectors = [
                "button[type='submit']",
                ".continue-btn",
                ".next-btn",
                ".btn-primary",
                ".mat-raised-button"
            ]
            
            continue_xpaths = [
                "//button[contains(text(), 'Devam')]",
                "//button[contains(text(), 'Continue')]",
                "//button[contains(text(), 'İleri')]",
                "//button[contains(text(), 'Next')]",
                "//input[@type='submit']"
            ]
            
            continue_button = self._find_element_by_selectors(driver, continue_selectors, continue_xpaths)
            
            if continue_button:
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", continue_button)
                self.human_wait(1, 2)
                
                if self.human_click(driver, continue_button):
                    self.logger.info(f"Sekme {tab_number}: Devam butonuna anti-detection ile tıklandı!")
                    self.human_wait(3, 6)
                    return True
                else:
                    self.logger.error(f"Sekme {tab_number}: Devam butonu tıklama başarısız")
                    return False
            else:
                self.logger.warning(f"Sekme {tab_number}: Devam butonu bulunamadı")
                return False
                
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Devam butonu hatası: {str(e)}")
            return False
    
    def _fill_form_field(self, driver, field_type, value, label, tab_number):
        """Anti-Detection Form alanını doldur"""
        try:
            # Field type'a göre selector'ları belirle
            field_selectors = {
                "firstName": [
                    "input[name*='firstName']", "input[name*='first_name']", "input[name*='firstname']",
                    "input[placeholder*='Ad']", "input[placeholder*='First']", "input[placeholder*='İsim']",
                    "input[id*='firstName']", "input[id*='first_name']", "[formcontrolname*='firstName']"
                ],
                "lastName": [
                    "input[name*='lastName']", "input[name*='surname']", "input[name*='last_name']",
                    "input[placeholder*='Soyad']", "input[placeholder*='Last']", "input[placeholder*='Surname']",
                    "input[id*='lastName']", "input[id*='surname']", "[formcontrolname*='lastName']"
                ],
                "passport": [
                    "input[name*='passport']", "input[name*='document']", "input[placeholder*='Pasaport']",
                    "input[placeholder*='Passport']", "input[id*='passport']", "[formcontrolname*='passport']"
                ],
                "birthDate": [
                    "input[name*='birth']", "input[name*='dob']", "input[type='date']",
                    "input[placeholder*='Doğum']", "input[placeholder*='Birth']", "input[id*='birth']",
                    "[formcontrolname*='birth']"
                ],
                "passportExpiry": [
                    "input[name*='expiry']", "input[name*='expire']", "input[placeholder*='Bitiş']",
                    "input[placeholder*='Expiry']", "input[id*='expiry']", "[formcontrolname*='expiry']"
                ],
                "email": [
                    "input[type='email']", "input[name*='email']", "input[placeholder*='Email']",
                    "input[placeholder*='E-mail']", "[formcontrolname*='email']"
                ],
                "phone": [
                    "input[type='tel']", "input[name*='phone']", "input[name*='telefon']",
                    "input[placeholder*='Telefon']", "input[placeholder*='Phone']", "[formcontrolname*='phone']"
                ]
            }
            
            # XPath selectors
            xpath_selectors = {
                "firstName": ["//input[contains(@placeholder, 'Ad')]", "//input[contains(@placeholder, 'First')]"],
                "lastName": ["//input[contains(@placeholder, 'Soyad')]", "//input[contains(@placeholder, 'Last')]"],
                "passport": ["//input[contains(@placeholder, 'Pasaport')]", "//input[contains(@placeholder, 'Passport')]"],
                "birthDate": ["//input[contains(@placeholder, 'Doğum')]"],
                "passportExpiry": ["//input[contains(@placeholder, 'Bitiş')]", "//input[contains(@placeholder, 'Expiry')]"],
                "email": ["//input[contains(@placeholder, 'Email')]"],
                "phone": ["//input[contains(@placeholder, 'Telefon')]", "//input[contains(@placeholder, 'Phone')]"]
            }
            
            selectors = field_selectors.get(field_type, [])
            xpaths = xpath_selectors.get(field_type, [])
            
            field = self._find_element_by_selectors(driver, selectors, xpaths)
            
            if field:
                # Alan keşif simülasyonu
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", field)
                self.human_wait(0.5, 1.2)
                
                # Tarih alanları için özel format
                if field_type in ["birthDate", "passportExpiry"]:
                    field_type_attr = field.get_attribute('type')
                    if field_type_attr == 'date':
                        value = self._convert_date_format(value, 'html5')
                
                # Anti-detection yazma
                self.human_type(field, value, driver)
                
                self.logger.info(f"Sekme {tab_number}: {label} anti-detection ile girildi: {value}")
                return True
            else:
                self.logger.warning(f"Sekme {tab_number}: {label} alanı bulunamadı")
                return False
                
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: {label} doldurma hatası: {str(e)}")
            return False
    
    def _select_nationality(self, driver, nationality, tab_number):
        """Anti-Detection Uyruk seçimi"""
        try:
            nationality_selectors = [
                "select[name*='nationality']",
                "select[name*='country']",
                "mat-select[aria-label*='Uyruk']",
                "mat-select[aria-label*='Nationality']",
                "[formcontrolname*='nationality']",
                "[formcontrolname*='country']"
            ]
            
            dropdown = self._find_element_by_selectors(driver, nationality_selectors)
            
            if dropdown:
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", dropdown)
                self.human_wait(1, 2)
                
                if self.human_click(driver, dropdown):
                    self.human_wait(2, 4)
                    
                    # Türkiye seçeneğini ara
                    turkey_xpaths = [
                        "//mat-option[contains(text(), 'Türkiye')]",
                        "//mat-option[contains(text(), 'Turkey')]",
                        "//option[contains(text(), 'Türkiye')]",
                        "//option[contains(text(), 'Turkey')]",
                        "//li[contains(text(), 'Türkiye')]",
                        "//li[contains(text(), 'Turkey')]"
                    ]
                    
                    for xpath in turkey_xpaths:
                        try:
                            option_elements = driver.find_elements(By.XPATH, xpath)
                            for option in option_elements:
                                if option.is_displayed():
                                    if self.human_click(driver, option):
                                        self.logger.info(f"Sekme {tab_number}: {nationality} uyruğu anti-detection ile seçildi!")
                                        self.human_wait(1, 2)
                                        return True
                        except Exception:
                            continue
                    
                    self.logger.warning(f"Sekme {tab_number}: {nationality} seçeneği bulunamadı")
                    return False
                else:
                    self.logger.error(f"Sekme {tab_number}: Uyruk dropdown tıklama başarısız")
                    return False
            else:
                self.logger.warning(f"Sekme {tab_number}: Uyruk dropdown'u bulunamadı")
                return False
                
        except Exception as e:
            self