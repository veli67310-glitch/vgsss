# personalized_form_filler.py - Kişiselleştirilmiş Form Doldurma Modülü
import time
import random
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

try:
    from enhanced_config import GelismisConfig as Config
except ImportError:
    from config import Config

class PersonalizedFormFiller:
    """Kişiselleştirilmiş Anti-Detection Form doldurma işleyici sınıfı"""
    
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
                    element.send_keys(Keys.BACKSPACE)
                    time.sleep(random.uniform(0.1, 0.3))
                    element.send_keys(char)
            
            # Yazma tamamlandıktan sonra kısa bekle
            self.human_wait(0.3, 0.8)
            
        except Exception:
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
            
            # İnsan benzeri tıklama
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
            
        except Exception:
            # Fallback
            try:
                driver.execute_script("arguments[0].click();", element)
                time.sleep(0.5)
                return True
            except Exception as inner_e:
                self.logger.error(f"Human click error: {str(inner_e)}")
                return False
    
    def handle_personalized_application_details(self, driver, tab_number):
        """KİŞİSELLEŞTİRİLMİŞ Başvuru detayları formunu doldur"""
        try:
            self.logger.info(f"Sekme {tab_number}: Kişiselleştirilmiş başvuru detayları işleniyor...")
            
            # Sayfa yüklenmesini bekle ve insan davranışı simülasyonu
            self.human_wait(3, 6)
            self._simulate_page_exploration(driver, tab_number)
            
            # Kişi bilgisini al (sekme numarasına göre)
            person_index = (tab_number - 1) % len(self.person_data)
            person = self.person_data[person_index]
            
            self.logger.info(f"Sekme {tab_number}: {person['first_name']} {person['last_name']} için başvuru detayları...")
            self.logger.info(f"Merkez: {person['application_center']}")
            self.logger.info(f"Kategori: {person['visa_category']} -> {person['visa_subcategory']}")
            
            current_url = driver.current_url
            self.logger.info(f"Sekme {tab_number}: Mevcut URL: {current_url}")
            
            
            # 1. KİŞİSEL Uygulama Merkezi Seçimi
            success1 = self._select_personalized_application_center(driver, tab_number, person)
            
            if success1:
                self.human_wait(2, 4)
                self._simulate_post_selection_behavior(driver)
            
            # 2. KİŞİSEL Başvuru Kategorisi Seçimi
            success2 = self._select_personalized_visa_category(driver, tab_number, person)
            
            if success2:
                self.human_wait(2, 4)
                self._simulate_post_selection_behavior(driver)
            
            # 3. KİŞİSEL Alt Kategori Seçimi
            success3 = self._select_personalized_visa_subcategory(driver, tab_number, person)
            
            if success3:
                self.human_wait(2, 4)
                self._simulate_post_selection_behavior(driver)
            
            # 4. Devam Et Butonu
            success4 = self._click_continue_button(driver, tab_number)
            
            # Sonuç değerlendirmesi
            success_count = sum([success1, success2, success3, success4])
            self.logger.info(f"Sekme {tab_number}: {success_count}/4 kişiselleştirilmiş işlem tamamlandı")
            
            if success_count >= 3:  # En az 3 başarılı olsun
                self.logger.info(f"Sekme {tab_number}: Kişiselleştirilmiş başvuru detayları başarıyla işlendi")
                return True
            else:
                self.logger.warning(f"Sekme {tab_number}: Manuel müdahale gerekebilir")
                return True
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Kişiselleştirilmiş başvuru detayları hatası: {str(e)}")
            return False
    
    def _select_personalized_application_center(self, driver, tab_number, person):
        """KİŞİSEL uygulama merkezi seçimi"""
        try:
            target_center = person['application_center']
            self.logger.info(f"Sekme {tab_number}: '{target_center}' merkezi seçiliyor...")
            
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
                "//label[contains(text(), 'center')]/following-sibling::*//select"
            ]
            
            center_dropdown = self._find_element_by_selectors(driver, center_selectors, xpath_selectors)
            
            if center_dropdown:
                driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", center_dropdown)
                self.human_wait(1, 2)
                
                if self.human_click(driver, center_dropdown):
                    self.human_wait(2, 4)
                    
                    # Kişiye özel merkez seçeneğini ara
                    center_search_terms = [
                        target_center,  # Tam eşleşme
                        target_center.split()[-1],  # Son kelime (ISTANBUL, ANKARA vs.)
                        'ISTANBUL' if 'ISTANBUL' in target_center else 'ANKARA'
                    ]
                    
                    for search_term in center_search_terms:
                        center_xpaths = [
                            f"//mat-option[contains(text(), '{search_term}')]",
                            f"//option[contains(text(), '{search_term}')]",
                            f"//li[contains(text(), '{search_term}')]",
                            f"//div[contains(text(), '{search_term}')][@role='option']"
                        ]
                        
                        for xpath in center_xpaths:
                            try:
                                option_elements = driver.find_elements(By.XPATH, xpath)
                                for option in option_elements:
                                    if option.is_displayed():
                                        option_text = option.get_attribute('textContent').strip()
                                        if self.human_click(driver, option):
                                            self.logger.info(f"Sekme {tab_number}: Merkez seçildi: {option_text}")
                                            self.human_wait(1, 2)
                                            return True
                            except Exception:
                                continue
                    
                    self.logger.warning(f"Sekme {tab_number}: '{target_center}' seçeneği bulunamadı")
                    return False
                else:
                    self.logger.error(f"Sekme {tab_number}: Merkez dropdown tıklama başarısız")
                    return False
            else:
                self.logger.warning(f"Sekme {tab_number}: Merkez dropdown bulunamadı")
                return False
                
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Merkez seçimi hatası: {str(e)}")
            return False
    
    def _select_personalized_visa_category(self, driver, tab_number, person):
        """KİŞİSEL vize kategorisi seçimi"""
        try:
            target_category = person['visa_category']
            self.logger.info(f"Sekme {tab_number}: '{target_category}' kategorisi seçiliyor...")
            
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
                    
                    # Kişiye özel kategori seçeneğini ara
                    category_xpaths = [
                        f"//mat-option[contains(text(), '{target_category}')]",
                        f"//option[contains(text(), '{target_category}')]",
                        f"//li[contains(text(), '{target_category}')]",
                        f"//div[contains(text(), '{target_category}')][@role='option']",
                        # Alternatif arama (sadece harf kısmı)
                        f"//mat-option[contains(text(), '{target_category[0]}')]",
                        f"//option[contains(text(), '{target_category[0]}')]"
                    ]
                    
                    for xpath in category_xpaths:
                        try:
                            option_elements = driver.find_elements(By.XPATH, xpath)
                            for option in option_elements:
                                if option.is_displayed():
                                    option_text = option.get_attribute('textContent').strip()
                                    # Tam eşleşme veya başlangıç eşleşmesi kontrol et
                                    if (target_category.lower() in option_text.lower() or 
                                        option_text.lower().startswith(target_category[0].lower())):
                                        if self.human_click(driver, option):
                                            self.logger.info(f"Sekme {tab_number}: Kategori seçildi: {option_text}")
                                            self.human_wait(1, 2)
                                            return True
                        except Exception:
                            continue
                    
                    self.logger.warning(f"Sekme {tab_number}: '{target_category}' seçeneği bulunamadı")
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
    
    def _select_personalized_visa_subcategory(self, driver, tab_number, person):
        """KİŞİSEL vize alt kategorisi seçimi"""
        try:
            target_subcategory = person['visa_subcategory']
            self.logger.info(f"Sekme {tab_number}: '{target_subcategory}' alt kategorisi seçiliyor...")
            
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
                    
                    # Kişiye özel alt kategori seçeneğini ara
                    subcategory_search_terms = [
                        target_subcategory,  # Tam eşleşme
                        target_subcategory.split('-')[0],  # İlk kısım (D, C, A vs.)
                        target_subcategory.split()[-1] if ' ' in target_subcategory else target_subcategory  # Son kelime
                    ]
                    
                    for search_term in subcategory_search_terms:
                        subcategory_xpaths = [
                            f"//mat-option[contains(text(), '{search_term}')]",
                            f"//option[contains(text(), '{search_term}')]",
                            f"//li[contains(text(), '{search_term}')]",
                            f"//div[contains(text(), '{search_term}')][@role='option']"
                        ]
                        
                        for xpath in subcategory_xpaths:
                            try:
                                option_elements = driver.find_elements(By.XPATH, xpath)
                                for option in option_elements:
                                    if option.is_displayed():
                                        if self.human_click(driver, option):
                                            self.logger.info(f"Sekme {tab_number}: Alt kategori seçildi: {option.text}")
                                            return True
                            except Exception as e:
                                self.logger.debug(f"Sekme {tab_number}: Alt kategori seçim hatası: {str(e)}")
                                continue
                    
                    self.logger.warning(f"Sekme {tab_number}: Alt kategori seçilemedi: {target_subcategory}")
                    return False
                else:
                    self.logger.error(f"Sekme {tab_number}: Alt kategori dropdown'u tıklanamadı")
                    return False
            else:
                self.logger.error(f"Sekme {tab_number}: Alt kategori dropdown'u bulunamadı")
                return False
                
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Alt kategori seçimi hatası: {str(e)}")
            return False