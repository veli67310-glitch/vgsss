# payment_handover.py - Ödeme Sayfasında Kontrol Bırakma Modülü
import time
import logging
from selenium.webdriver.common.by import By

class PaymentHandoverHandler:
    """Ödeme sayfasında kullanıcıya kontrol bırakma işleyici"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def handle_payment_handover(self, driver, tab_number):
        """Ödeme sayfasında kullanıcıya kontrolü bırak"""
        try:
            self.logger.info(f"Sekme {tab_number}: Ödeme sayfası tespit edildi")
            
            # 1. Ödeme sayfasını analiz et
            payment_info = self._analyze_payment_page(driver, tab_number)
            
            # 2. Kullanıcıyı bilgilendir
            self._show_payment_information(payment_info, tab_number)
            
            # 3. Manuel ödeme için bekle
            return self._wait_for_manual_payment(driver, tab_number)
            
        except Exception as e:
            self.logger.error(f"Sekme {tab_number}: Ödeme handover hatası: {str(e)}")
            return False
    
    def _analyze_payment_page(self, driver, tab_number):
        """Ödeme sayfasını analiz et ve bilgileri çıkar"""
        try:
            self.logger.info(f"Sekme {tab_number}: Ödeme sayfası analiz ediliyor...")
            
            payment_info = {
                'amount': None,
                'currency': None,
                'service_type': None,
                'payment_methods': [],
                'page_title': None
            }
            
            # Sayfa başlığını al
            try:
                payment_info['page_title'] = driver.title
            except:
                pass
            
            # Ödeme tutarını bul
            payment_info['amount'] = self._extract_payment_amount(driver)
            
            # Hizmet türünü tespit et
            payment_info['service_type'] = self._detect_service_type(driver)
            
            # Mevcut ödeme yöntemlerini bul
            payment_info['payment_methods'] = self._find_payment_methods(driver)
            
            return payment_info
            
        except Exception as e:
            self.logger.error(f"Ödeme sayfası analizi hatası: {str(e)}")
            return {}
    
    def _extract_payment_amount(self, driver):
        """Ödeme tutarını çıkar"""
        try:
            # Yaygın tutar göstergeleri
            amount_selectors = [
                ".total-amount",
                ".payment-amount", 
                ".amount",
                ".price",
                ".total",
                ".fee",
                ".cost",
                "[class*='amount']",
                "[class*='total']",
                "[class*='price']",
                "[class*='fee']"
            ]
            
            amount_xpaths = [
                "//span[contains(text(), '₺')]",
                "//div[contains(text(), '€')]",
                "//span[contains(text(), '$')]",
                "//div[contains(text(), 'USD')]",
                "//span[contains(text(), 'EUR')]",
                "//div[contains(text(), 'TL')]",
                "//span[contains(text(), 'Total')]",
                "//div[contains(text(), 'Toplam')]",
                "//span[contains(text(), 'Amount')]",
                "//div[contains(text(), 'Tutar')]"
            ]
            
            # CSS selectors ile ara
            for selector in amount_selectors:
                try:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        if element.is_displayed():
                            amount_text = element.text.strip()
                            # Para birimi sembolleri varsa al
                            if any(currency in amount_text for currency in ['₺', '€', '$', 'USD', 'EUR', 'TL']):
                                return amount_text
                except Exception:
                    continue
            
            # XPath ile ara
            for xpath in amount_xpaths:
                try:
                    elements = driver.find_elements(By.XPATH, xpath)
                    for element in elements:
                        if element.is_displayed():
                            return element.text.strip()
                except Exception:
                    continue
            
            # Sayısal değerleri ara
            try:
                import re
                page_text = driver.page_source
                # Türk Lirası için
                tl_pattern = r'(\d+(?:,\d{3})*(?:\.\d{2})?)\s*(?:₺|TL|Turkish Lira)'
                tl_matches = re.findall(tl_pattern, page_text, re.IGNORECASE)
                if tl_matches:
                    return f"{tl_matches[0]} TL"
                
                # Euro için
                eur_pattern = r'(\d+(?:,\d{3})*(?:\.\d{2})?)\s*(?:€|EUR|Euro)'
                eur_matches = re.findall(eur_pattern, page_text, re.IGNORECASE)
                if eur_matches:
                    return f"{eur_matches[0]} EUR"
                
                # Dolar için
                usd_pattern = r'\$(\d+(?:,\d{3})*(?:\.\d{2})?)'
                usd_matches = re.findall(usd_pattern, page_text)
                if usd_matches:
                    return f"${usd_matches[0]}"
            except:
                pass
            
            return "Tutar tespit edilemedi"
            
        except Exception:
            return "Bilinmeyen tutar"
    
    def _detect_service_type(self, driver):
        """Hizmet türünü tespit et"""
        try:
            current_url = driver.current_url.lower()
            page_source = driver.page_source.lower()
            
            service_indicators = {
                'Vize Başvuru Ücreti': ['visa', 'vize', 'application fee', 'başvuru ücreti'],
                'Randevu Ücreti': ['appointment', 'randevu', 'booking fee', 'rezervasyon'],
                'Hizmet Bedeli': ['service fee', 'hizmet bedeli', 'processing fee'],
                'Premium Hizmet': ['premium', 'express', 'urgent', 'acil', 'hızlı'],
                'SMS Bildirim': ['sms', 'notification', 'bildirim'],
                'Kurier Hizmet': ['courier', 'kurye', 'delivery', 'teslimat']
            }
            
            for service_type, indicators in service_indicators.items():
                if any(indicator in current_url or indicator in page_source 
                       for indicator in indicators):
                    return service_type
            
            return "Genel Hizmet Ücreti"
            
        except Exception:
            return "Bilinmeyen Hizmet"
    
    def _find_payment_methods(self, driver):
        """Mevcut ödeme yöntemlerini bul"""
        try:
            payment_methods = []
            
            # Kredi kartı göstergeleri
            card_selectors = [
                "img[alt*='visa']", "img[alt*='Visa']",
                "img[alt*='mastercard']", "img[alt*='Mastercard']",
                "img[alt*='american express']", "img[alt*='amex']",
                ".payment-method", ".card-option",
                "[data-method='card']", "[data-method='credit']"
            ]
            
            for selector in card_selectors:
                try:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    if elements:
                        payment_methods.append("Kredi/Banka Kartı")
                        break
                except:
                    continue
            
            # PayPal göstergeleri
            paypal_selectors = [
                "img[alt*='paypal']", "img[alt*='PayPal']",
                "[data-method='paypal']", ".paypal-option"
            ]
            
            for selector in paypal_selectors:
                try:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    if elements:
                        payment_methods.append("PayPal")
                        break
                except:
                    continue
            
            # Banka transferi göstergeleri
            bank_indicators = ['bank transfer', 'wire transfer', 'banka havalesi', 'havale']
            page_text = driver.page_source.lower()
            
            if any(indicator in page_text for indicator in bank_indicators):
                payment_methods.append("Banka Havalesi")
            
            return payment_methods if payment_methods else ["Standart Ödeme Yöntemleri"]
            
        except Exception:
            return ["Bilinmeyen Ödeme Yöntemleri"]
    
    def _show_payment_information(self, payment_info, tab_number):
        """Ödeme bilgilerini kullanıcıya göster"""
        try:
            print(f"\n{'='*70}")
            print(f"🔔 ÖDEME SAYFASINA ULAŞILDI - SEKME {tab_number}")
            print(f"{'='*70}")
            
            if payment_info.get('page_title'):
                print(f"📄 Sayfa: {payment_info['page_title']}")
            
            if payment_info.get('service_type'):
                print(f"🏷️  Hizmet Türü: {payment_info['service_type']}")
            
            if payment_info.get('amount'):
                print(f"💰 Ödeme Tutarı: {payment_info['amount']}")
            else:
                print(f"💰 Ödeme Tutarı: Sayfada kontrol edin")
            
            if payment_info.get('payment_methods'):
                print(f"💳 Ödeme Yöntemleri: {', '.join(payment_info['payment_methods'])}")
            
            print(f"\n📝 YAPMANIZ GEREKENLER:")
            print(f"   1. Ödeme tutarını kontrol edin")
            print(f"   2. Ödeme yöntemini seçin")
            print(f"   3. Kart bilgilerinizi girin (güvenli bağlantıda)")
            print(f"   4. Ödeme işlemini tamamlayın")
            print(f"   5. Bot otomatik olarak devam edecek")
            
            print(f"\n⚠️  GÜVENLİK UYARILARI:")
            print(f"   • Sadece https:// ile başlayan güvenli sayfalarda ödeme yapın")
            print(f"   • Kart bilgilerinizi sadece resmi sitelerde girin")
            print(f"   • İşlem sonrası mutlaka e-posta/SMS onayı kontrol edin")
            
            print(f"\n🤖 Bot Durumu: Manuel ödeme bekleniyor...")
            print(f"   Ödeme tamamlandıktan sonra bot otomatik devam edecek")
            print(f"   Maksimum bekleme süresi: 15 dakika")
            print(f"{'='*70}\n")
            
        except Exception as e:
            self.logger.error(f"Bilgi gösterimi hatası: {str(e)}")
            # Basit fallback mesajı
            print(f"\n🔔 SEKME {tab_number}: ÖDEME SAYFASI - Manuel ödeme gerekli!")
            print(f"Ödeme tamamlandıktan sonra bot devam edecek.\n")
    
    def _wait_for_manual_payment(self, driver, tab_number):
        """Manuel ödeme tamamlanmasını bekle"""
        try:
            self.logger.info(f"Sekme {tab_number}: Manuel ödeme bekleniyor...")
            
            start_time = time.time()
            max_wait_time = 15 * 60  # 15 dakika
            check_interval = 10  # 10 saniyede bir kontrol
            
            last_url = driver.current_url
            
            while time.time() - start_time < max_wait_time:
                try:
                    current_url = driver.current_url
                    
                    # URL değişikliği kontrolü (ödeme sayfasından çıkış)
                    if current_url != last_url:
                        self.logger.info(f"Sekme {tab_number}: URL değişikliği tespit edildi")
                        
                        # Ödeme sayfası göstergelerinin kaybolduğunu kontrol et
                        if not self._is_payment_page(driver):
                            self.logger.info(f"Sekme {tab_number}: Ödeme sayfasından çıkıldı")
                            time.sleep(3)  # Sayfa geçişini bekle
                            return True
                    
                    # Başarı sayfası kontrolü
                    if self._check_payment_success_page(driver):
                        self.logger.info(f"Sekme {tab_number}: Ödeme başarı sayfası tespit edildi!")
                        return True
                    
                    # Hata sayfası kontrolü
                    if self._check_payment_error_page(driver):
                        self.logger.warning(f"Sekme {tab_number}: Ödeme hatası tespit edildi")
                        print(f"⚠️  Sekme {tab_number}: Ödeme hatası - Lütfen tekrar deneyin")
                        # Hata durumunda da devam et
                        return True
                    
                    # Durumu güncelle (her 30 saniyede bir)
                    elapsed_time = time.time() - start_time
                    if int(elapsed_time) % 30 == 0:
                        remaining_minutes = (max_wait_time - elapsed_time) // 60
                        print(f"🕒 Sekme {tab_number}: Manuel ödeme bekleniyor... (Kalan: {remaining_minutes:.0f} dakika)")
                    
                    last_url = current_url
                    time.sleep(check_interval)
                    
                except Exception as inner_e:
                    self.logger.warning(f"Bekleme döngüsü hatası: {str(inner_e)}")
                    time.sleep(check_interval)
            
            # Timeout durumu
            self.logger.warning(f"Sekme {tab_number}: Manuel ödeme timeout (15 dakika)")
            print(f"⏰ Sekme {tab_number}: Ödeme bekleme süresi doldu")
            print(f"   Bot manuel kontrole geçiyor...")
            return True  # Timeout olsa bile devam et
            
        except Exception as e:
            self.logger.error(f"Manuel ödeme bekleme hatası: {str(e)}")
            return True  # Hata durumunda bile devam et
    
    def _is_payment_page(self, driver):
        """Hala ödeme sayfasında mı kontrol et"""
        try:
            payment_indicators = [
                'payment', 'checkout', 'billing', 'pay', 'ödeme',
                'card', 'kart', 'total', 'toplam', 'amount', 'tutar'
            ]
            
            current_url = driver.current_url.lower()
            page_source = driver.page_source.lower()
            
            return any(indicator in current_url or indicator in page_source 
                      for indicator in payment_indicators)
            
        except Exception:
            return False
    
    def _check_payment_success_page(self, driver):
        """Ödeme başarı sayfası kontrolü"""
        try:
            success_indicators = [
                'success', 'başarılı', 'successful', 'complete', 'completed',
                'tamamlandı', 'confirmed', 'onaylandı', 'thank you', 'teşekkür',
                'receipt', 'fiş', 'confirmation', 'onay'
            ]
            
            current_url = driver.current_url.lower()
            page_source = driver.page_source.lower()
            page_title = driver.title.lower()
            
            return any(indicator in current_url or 
                      indicator in page_source or 
                      indicator in page_title
                      for indicator in success_indicators)
            
        except Exception:
            return False
    
    def _check_payment_error_page(self, driver):
        """Ödeme hata sayfası kontrolü"""
        try:
            error_indicators = [
                'error', 'hata', 'failed', 'başarısız', 'declined', 'reddedildi',
                'invalid', 'geçersiz', 'expired', 'süresi dolmuş', 'timeout'
            ]
            
            current_url = driver.current_url.lower()
            page_source = driver.page_source.lower()
            page_title = driver.title.lower()
            
            return any(indicator in current_url or 
                      indicator in page_source or 
                      indicator in page_title
                      for indicator in error_indicators)
            
        except Exception:
            return False

# Ana bot entegrasyonu için yardımcı fonksiyon
def integrate_payment_handover():
    """Ana bot koduna entegrasyon kılavuzu"""
    integration_guide = """
    # Ana bot kodunuza eklenecek kısımlar:
    
    # 1. Import
    from payment_handover import PaymentHandoverHandler
    
    # 2. Bot sınıfında initialization
    self.payment_handler = PaymentHandoverHandler()
    
    # 3. Sayfa durumu kontrolüne ekleme (navigation_handler.py)
    elif page_status == "payment":
        return self.payment_handler.handle_payment_handover(driver, tab_number)
    
    # 4. Sayfa tespiti (navigation_handler.py check_page_status metoduna)
    payment_indicators = [
        'payment' in current_url, 'checkout' in current_url,
        'ödeme' in current_url, 'billing' in current_url,
        'card number' in page_content, 'kart numarası' in page_content
    ]
    if any(payment_indicators):
        return "payment"
    """
    return integration_guide