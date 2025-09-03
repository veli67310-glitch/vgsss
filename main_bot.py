# main_bot.py - Anti-Detection Ana bot sınıfı ve çalıştırma scripti
import time
import sys
import platform
import random

try:
    from config import Config
    from webdriver_manager import EdgeDriverManager  
    from captcha_solver import CaptchaSolver
    from sms_handler import SMSHandler
    from anti_detection_form import FormFiller
    from navigation_handler import NavigationHandler
except ImportError as e:
    print(f"❌ Import hatası: {e}")
    print("🔍 Tüm Python dosyalarının aynı klasörde olduğundan emin olun")
    sys.exit(1)

class EdgeAutomationBot:
    """Anti-Detection Ana otomasyon bot sınıfı"""
    
    def __init__(self):
        self.drivers = []
        self.driver_manager = EdgeDriverManager()
        self.captcha_solver = CaptchaSolver()
        self.sms_handler = SMSHandler()
        self.form_filler = FormFiller()
        self.navigation_handler = NavigationHandler()
    
    def check_requirements(self):
        """Sistem gereksinimlerini kontrol et"""
        print("🔍 Sistem gereksinimleri kontrol ediliyor...")
        
        # Python modülleri kontrolü
        missing_modules = []
        
        try:
            import selenium
            print("✅ Selenium modülü: Bulundu")
        except ImportError:
            missing_modules.append("selenium")
            print("❌ Selenium modülü: Bulunamadı!")
        
        try:
            import requests
            print("✅ Requests modülü: Bulundu")
        except ImportError:
            missing_modules.append("requests")
            print("❌ Requests modülü: Bulunamadı!")
        
        try:
            from webdriver_manager.microsoft import EdgeChromiumDriverManager
            print("✅ webdriver-manager modülü: Bulundu")
        except ImportError:
            print("⚠️ webdriver-manager modülü: Bulunamadı (opsiyonel)")
            print("📦 Otomatik driver yönetimi için: pip install webdriver-manager")
        
        if missing_modules:
            print(f"\n❌ Eksik modüller: {', '.join(missing_modules)}")
            print("📦 Yüklemek için:")
            for module in missing_modules:
                print(f"   pip install {module}")
            return False
        
        # Sistem bilgisi
        system = platform.system()
        python_version = sys.version.split()[0]
        print(f"🖥️ İşletim sistemi: {system}")
        print(f"🐍 Python sürümü: {python_version}")
        
        return True
    
    def test_api_connections(self):
        """API bağlantılarını test et"""
        print("🌐 API bağlantıları kontrol ediliyor...")
        
        # CapSolver API testi
        captcha_status = self.captcha_solver.test_api_connection()
        
        # SMS Gateway testi
        sms_status = self.sms_handler.test_sms_gateway()
        
        return captcha_status or sms_status  # En az biri çalışıyor olsun
    
    def setup_webdriver(self):
        """Anti-Detection WebDriver kurulumunu yap"""
        print("🔧 Anti-Detection Edge WebDriver kurulumu kontrol ediliyor...")
        
        if self.driver_manager.setup_driver():
            print("✅ Anti-Detection Edge WebDriver hazır!")
            return True
        else:
            print("❌ Edge WebDriver kurulumu başarısız!")
            print("\n🔍 Çözüm önerileri:")
            print("1️⃣ webdriver-manager yükleyin:")
            print("   pip install webdriver-manager")
            print("2️⃣ Microsoft Edge'i güncelleyin:")
            print("   edge://settings/help")
            print("3️⃣ Manuel WebDriver indirin:")
            print("   https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/")
            print("4️⃣ İndirdiğiniz dosyayı 'webdriver' klasörüne koyun")
            return False
    
    def process_single_tab(self, tab_number):
        """Anti-Detection Tek sekme işleme - 403 Bypass ile"""
        try:
            print(f"\n{'='*50}")
            print(f"📄 SEKME {tab_number} ANTİ-DETECTİON İŞLEME BAŞLANIYOR")
            print(f"🛡️ 403 BYPASS KORUMALARI AKTİF")
            print(f"{'='*50}")
            
            # Driver oluştur (anti-detection özelliklerle)
            driver = self.driver_manager.create_driver()
            self.drivers.append(driver)
            
            # İnsan benzeri davranış başlat (arka planda)
            self.driver_manager.add_human_behavior(driver)
            
            # Kısa başlangıç beklemesi
            initial_wait = random.uniform(1, 3)
            print(f"⏳ Sekme {tab_number}: Başlangıç hazırlığı: {initial_wait:.1f}s")
            time.sleep(initial_wait)
            
            # 403 Bypass ile hedef siteye git
            print(f"🛡️ Sekme {tab_number}: 403 Bypass ile {Config.TARGET_URL} yükleniyor...")
            navigation_success = self.navigation_handler.navigate_to_target_with_bypass(driver, tab_number)
            
            if not navigation_success:
                print(f"❌ Sekme {tab_number}: Site erişimi başarısız - 403 Bypass çalışmadı")
                return False
            
            # Sayfa yükleme sonrası insan davranışı simülasyonu
            self._simulate_initial_page_behavior(driver, tab_number)
            
            # Sayfa bilgilerini al
            try:
                page_title = driver.title
                current_url = driver.current_url
                print(f"📄 Sekme {tab_number} Başlık: {page_title}")
                print(f"🔗 Sekme {tab_number} URL: {current_url}")
            except Exception:
                print(f"⚠️ Sekme {tab_number}: Sayfa bilgileri alınamadı")
            
            # Ana işlem akışı
            return self._execute_main_flow(driver, tab_number)
            
        except Exception as e:
            print(f"❌ Sekme {tab_number} işleme hatası: {str(e)}")
            return False
    
    def _simulate_initial_page_behavior(self, driver, tab_number):
        """İlk sayfa yükleme sonrası insan davranışı simülasyonu"""
        try:
            print(f"👁️ Sekme {tab_number}: İlk sayfa keşfi simülasyonu...")
            
            # Sayfa yüklenmesini bekle
            time.sleep(random.uniform(3, 6))
            
            # Scroll hareketleri
            scroll_actions = [
                "window.scrollTo(0, 300);",
                "window.scrollTo(0, 150);", 
                "window.scrollTo(0, 0);"
            ]
            
            for action in scroll_actions:
                driver.execute_script(action)
                time.sleep(random.uniform(1, 2.5))
            
            # Mouse hareketi simülasyonu
            mouse_script = """
                for(let i = 0; i < 3; i++) {
                    setTimeout(() => {
                        let event = new MouseEvent('mousemove', {
                            clientX: Math.random() * window.innerWidth,
                            clientY: Math.random() * window.innerHeight,
                            bubbles: true
                        });
                        document.dispatchEvent(event);
                    }, i * 500);
                }
            """
            driver.execute_script(mouse_script)
            
            time.sleep(random.uniform(2, 4))
            
        except Exception as e:
            print(f"⚠️ Sekme {tab_number}: İlk sayfa simülasyonu hatası: {str(e)}")
    
    def _execute_main_flow(self, driver, tab_number):
        """Anti-Detection Ana işlem akışını çalıştır"""
        try:
            # 1. CAPTCHA Çözümü (anti-detection ile)
            print(f"🛡️ Sekme {tab_number}: Anti-Detection CAPTCHA kontrolü...")
            captcha_result = self.captcha_solver.solve_turnstile(driver, tab_number)
            if captcha_result:
                print(f"✅ Sekme {tab_number}: CAPTCHA işlemi tamamlandı")
                # CAPTCHA çözümü sonrası insan davranışı
                time.sleep(random.uniform(2, 4))
                self._simulate_post_captcha_behavior(driver, tab_number)
            else:
                print(f"⚠️ Sekme {tab_number}: CAPTCHA çözülemedi, devam ediliyor...")
            
            # 2. Login İşlemi (anti-detection ile)
            print(f"🔑 Sekme {tab_number}: Anti-Detection giriş işlemi...")
            login_result = self.navigation_handler.login_to_site(driver, tab_number)
            if not login_result:
                print(f"❌ Sekme {tab_number}: Giriş işlemi başarısız")
                return False
            
            # Giriş sonrası insan davranışı
            self._simulate_post_login_behavior(driver, tab_number)
            
            # 3. Sayfa Durumu Kontrolü ve Yönlendirme
            return self._handle_post_login_flow(driver, tab_number)
            
        except Exception as e:
            print(f"❌ Sekme {tab_number}: Ana işlem akış hatası: {str(e)}")
            return False
    
    def _simulate_post_captcha_behavior(self, driver, tab_number):
        """CAPTCHA sonrası insan davranışı simülasyonu"""
        try:
            print(f"🎭 Sekme {tab_number}: CAPTCHA sonrası davranış simülasyonu...")
            
            # Kısa bekle
            time.sleep(random.uniform(1, 3))
            
            # Mouse hareketi
            driver.execute_script("""
                let event = new MouseEvent('mousemove', {
                    clientX: Math.random() * window.innerWidth * 0.8,
                    clientY: Math.random() * window.innerHeight * 0.8,
                    bubbles: true
                });
                document.dispatchEvent(event);
            """)
            
            # Hafif scroll
            driver.execute_script("window.scrollTo(0, 100);")
            time.sleep(random.uniform(0.5, 1.5))
            driver.execute_script("window.scrollTo(0, 0);")
            
        except Exception:
            pass
    
    def _simulate_post_login_behavior(self, driver, tab_number):
        """Login sonrası insan davranışı simülasyonu"""
        try:
            print(f"🎭 Sekme {tab_number}: Login sonrası davranış simülasyonu...")
            
            # Login sonrası bekle
            time.sleep(random.uniform(3, 6))
            
            # Sayfa keşfi
            scroll_positions = [200, 400, 100, 0]
            for pos in scroll_positions:
                driver.execute_script(f"window.scrollTo(0, {pos});")
                time.sleep(random.uniform(0.8, 2))
            
            # Mouse aktivitesi
            for _ in range(2):
                driver.execute_script("""
                    let event = new MouseEvent('mousemove', {
                        clientX: Math.random() * window.innerWidth,
                        clientY: Math.random() * window.innerHeight,
                        bubbles: true
                    });
                    document.dispatchEvent(event);
                """)
                time.sleep(random.uniform(0.3, 0.8))
            
        except Exception:
            pass
    
    def _handle_post_login_flow(self, driver, tab_number):
        """Giriş sonrası işlem akışı"""
        try:
            max_steps = 10  # Sonsuz döngüyü önlemek için
            current_step = 0
            
            while current_step < max_steps:
                current_step += 1
                
                # Her adımda insan benzeri bekle
                time.sleep(random.uniform(2, 4))
                
                # Sayfa durumunu kontrol et
                page_status = self.navigation_handler.check_page_status(driver, tab_number)
                print(f"📊 Sekme {tab_number}: Sayfa durumu: {page_status}")
                
                if page_status == "sms_verification":
                    # SMS Doğrulama
                    print(f"📱 Sekme {tab_number}: SMS doğrulama işlemi...")
                    sms_result = self.sms_handler.handle_sms_verification(driver, tab_number)
                    if sms_result:
                        print(f"✅ Sekme {tab_number}: SMS doğrulama tamamlandı!")
                        # SMS sonrası insan davranışı
                        self._simulate_post_sms_behavior(driver, tab_number)
                    else:
                        print(f"⚠️ Sekme {tab_number}: SMS doğrulama problemi")
                    time.sleep(random.uniform(2, 4))
                    continue
                
                elif page_status == "dashboard":
                    # Dashboard - Rezervasyon Başlatma
                    print(f"🏠 Sekme {tab_number}: Dashboard sayfasında!")
                    dashboard_result = self.navigation_handler.handle_dashboard_navigation(driver, tab_number)
                    if dashboard_result:
                        print(f"✅ Sekme {tab_number}: Rezervasyon işlemi başlatıldı!")
                        time.sleep(random.uniform(3, 6))
                        continue
                    else:
                        print(f"⚠️ Sekme {tab_number}: Rezervasyon başlatma problemi")
                        break
                
                elif page_status == "application_details":
                    # Başvuru Detayları
                    print(f"📋 Sekme {tab_number}: Başvuru detayları sayfasında!")
                    app_details_result = self.form_filler.handle_application_details(driver, tab_number)
                    if app_details_result:
                        print(f"✅ Sekme {tab_number}: Başvuru detayları tamamlandı!")
                        time.sleep(random.uniform(3, 6))
                        continue
                    else:
                        print(f"⚠️ Sekme {tab_number}: Başvuru detayları problemi")
                        break
                
                elif page_status == "personal_info":
                    # Kişisel Bilgiler
                    print(f"👤 Sekme {tab_number}: Kişisel bilgiler sayfasında!")
                    personal_info_result = self.form_filler.handle_personal_information(driver, tab_number)
                    if personal_info_result:
                        print(f"🎉 Sekme {tab_number}: Kişisel bilgiler tamamlandı!")
                        print(f"🏆 Sekme {tab_number}: TÜM OTOMATİK İŞLEMLER TAMAMLANDI!")
                        break
                    else:
                        print(f"⚠️ Sekme {tab_number}: Kişisel bilgiler problemi")
                        break
                
                elif page_status == "login":
                    print(f"🔄 Sekme {tab_number}: Hala login sayfasında, tekrar deneniyor...")
                    time.sleep(random.uniform(3, 6))
                    continue
                
                elif page_status == "unknown":
                    print(f"❓ Sekme {tab_number}: Bilinmeyen sayfa durumu")
                    current_url = driver.current_url
                    print(f"🔗 Mevcut URL: {current_url}")
                    time.sleep(random.uniform(5, 8))
                    continue
                
                elif page_status == "error_403":
                    print(f"🚫 Sekme {tab_number}: 403 Forbidden hatası tespit edildi!")
                    print(f"🔄 Alternatif bypass yöntemi deneniyor...")
                    
                    # Alternatif bypass denemesi
                    retry_success = self.navigation_handler.navigate_to_target_with_bypass(driver, tab_number)
                    if retry_success:
                        print(f"✅ Sekme {tab_number}: Bypass başarılı, devam ediliyor")
                        continue
                    else:
                        print(f"❌ Sekme {tab_number}: Bypass başarısız, manuel müdahale gerekli")
                        break
                
                elif page_status == "error":
                    print(f"❌ Sekme {tab_number}: Sayfa durum kontrolü hatası")
                    break
            
            if current_step >= max_steps:
                print(f"⏰ Sekme {tab_number}: Maksimum adım sayısına ulaşıldı")
            
            return True
            
        except Exception as e:
            print(f"❌ Sekme {tab_number}: Giriş sonrası akış hatası: {str(e)}")
            return False
    
    def _simulate_post_sms_behavior(self, driver, tab_number):
        """SMS doğrulama sonrası insan davranışı simülasyonu"""
        try:
            print(f"🎭 Sekme {tab_number}: SMS sonrası davranış simülasyonu...")
            
            # Başarı sonrası doğal bekle
            time.sleep(random.uniform(2, 4))
            
            # Hafif sayfa aktivitesi
            driver.execute_script("window.scrollTo(0, 150);")
            time.sleep(random.uniform(1, 2))
            driver.execute_script("window.scrollTo(0, 0);")
            
        except Exception:
            pass
    
    def open_tabs(self, num_tabs=None):
        """Belirtilen sayıda anti-detection sekme aç ve işle"""
        if num_tabs is None:
            num_tabs = Config.DEFAULT_TAB_COUNT
        
        print(f"🚀 {num_tabs} adet anti-detection gizli sekme açılıyor ve işleniyor...")
        print("🛡️ Bot algılama koruması: Maksimum")
        
        successful_tabs = 0
        
        for i in range(num_tabs):
            try:
                # Sekmeler arası rastgele gecikme (daha doğal davranış)
                if i > 0:
                    tab_delay = random.uniform(Config.TAB_DELAY * 0.8, Config.TAB_DELAY * 1.2)
                    print(f"\n⏳ Bir sonraki sekme için {tab_delay:.1f} saniye bekleniyor...")
                    print(f"📊 İlerleme: {i}/{num_tabs} tamamlandı")
                    
                    for countdown in range(int(tab_delay), 0, -1):
                        print(f"⏱️ Kalan süre: {countdown} saniye", end='\r')
                        time.sleep(1)
                    print("\n")
                
                # Sekme işleme
                success = self.process_single_tab(i + 1)
                
                if success:
                    print(f"✅ Sekme {i + 1}: Anti-detection işlemler tamamlandı!")
                    successful_tabs += 1
                else:
                    print(f"⚠️ Sekme {i + 1}: İşlemler kısmen tamamlandı")
                
            except Exception as e:
                print(f"❌ Sekme {i + 1} açılırken hata: {str(e)}")
                print(f"🔄 Devam ediliyor...")
        
        print(f"\n{'='*60}")
        print(f"🎉 ANTİ-DETECTİON SEKME AÇMA İŞLEMİ TAMAMLANDI!")
        print(f"✅ Başarılı sekmeler: {successful_tabs}/{num_tabs}")
        print(f"🖥️ Toplam açık sekme: {len(self.drivers)}")
        print(f"🛡️ Bot algılama koruması aktif")
        print(f"⌨️ Sekmeler açık kalacak - Kapatmak için Ctrl+C")
        print(f"{'='*60}")
    
    def wait_indefinitely(self):
        """Sekmeler açık kalması için süresiz bekle"""
        try:
            print(f"\n📄 Anti-Detection bot aktif çalışmaya devam ediyor...")
            print(f"📊 Açık sekme sayısı: {len(self.drivers)}")
            print(f"🛡️ Bot algılama koruması sürekli aktif")
            print(f"⛔ Durdurmak için Ctrl+C tuşlarına basın")
            print(f"{'='*50}")
            
            check_interval = 60  # Her dakika kontrol
            last_check = time.time()
            
            while True:
                current_time = time.time()
                
                # Her dakika aktif sekme kontrolü
                if current_time - last_check >= check_interval:
                    active_tabs = 0
                    closed_tabs = []
                    
                    for i, driver in enumerate(self.drivers):
                        try:
                            # Driver'ın hala aktif olup olmadığını kontrol et
                            driver.current_url
                            active_tabs += 1
                        except Exception:
                            closed_tabs.append(i)
                    
                    if closed_tabs:
                        print(f"⚠️ {len(closed_tabs)} sekme kapanmış tespit edildi")
                        # Kapalı sekmeleri listeden çıkar
                        for i in reversed(closed_tabs):
                            self.drivers.pop(i)
                    
                    if active_tabs == 0:
                        print("ℹ️ Tüm sekmeler kapatılmış. Bot sonlandırılıyor.")
                        break
                    
                    if active_tabs != len(self.drivers):
                        print(f"📊 Güncel durum: {active_tabs} aktif sekme")
                    
                    last_check = current_time
                
                time.sleep(5)  # 5 saniye aralıklarla kontrol
                    
        except KeyboardInterrupt:
            print(f"\n⛔ Bot kullanıcı tarafından durduruldu (Ctrl+C)")
            self.close_all_tabs()
    
    def close_all_tabs(self):
        """Tüm sekmeleri güvenli şekilde kapat"""
        print(f"\n📄 Tüm sekmeler kapatılıyor...")
        
        closed_count = 0
        for i, driver in enumerate(self.drivers):
            try:
                driver.quit()
                closed_count += 1
                print(f"✅ Sekme {i + 1} kapatıldı")
            except Exception as e:
                print(f"⚠️ Sekme {i + 1} kapatılırken hata: {str(e)}")
        
        self.drivers.clear()
        print(f"🎯 {closed_count} sekme başarıyla kapatıldı")
        print(f"👋 Anti-Detection bot sonlandırıldı. Teşekkürler!")
    
    def run(self):
        """Ana çalıştırma fonksiyonu"""
        try:
            print("🚀 Anti-Detection Edge Otomasyon Botu Başlatılıyor...")
            print("=" * 60)
            print(f"🔧 Email: {Config.EMAIL}")
            print(f"🔑 Şifre: {'*' * len(Config.PASSWORD)}")
            print(f"🌐 Hedef Site: {Config.TARGET_URL}")
            print(f"📱 Telefon: {Config.PHONE_NUMBER}")
            print(f"🛡️ Anti-Detection Koruması: AKTİF")
            print("=" * 60)
            
            # 1. Sistem kontrolleri
            if not self.check_requirements():
                input("Enter tuşuna basarak çıkın...")
                return
            
            # 2. WebDriver kurulumu
            if not self.setup_webdriver():
                user_input = input("\nYine de devam etmek istiyor musunuz? (y/n): ").lower()
                if user_input != 'y':
                    print("❌ İşlem iptal edildi.")
                    return
            
            # 3. API kontrolleri
            self.test_api_connections()
            
            print("\n" + "=" * 60)
            print("🎯 ANTİ-DETECTİON BOT ÖZELLİKLERİ:")
            print("✅ Edge gizli sekmeler")
            print("✅ Otomatik Edge WebDriver kurulumu")
            print("✅ Gelişmiş CAPTCHA çözücü (CapSolver)")
            print("✅ Akıllı SMS kod algılama")
            print("✅ Otomatik form doldurma")
            print("✅ Manuel fallback sistemleri")
            print("✅ Gerçek zamanlı durum raporlama")
            print("✅ Hata kurtarma mekanizmaları")
            print("🛡️ BOT ALGILAMA KORUMALARI:")
            print("✅ WebDriver özelliklerini gizleme")
            print("✅ Gerçek kullanıcı agent'ları")
            print("✅ İnsan benzeri mouse hareketleri")
            print("✅ Doğal yazma simülasyonu")
            print("✅ Rastgele sayfa scroll'ları")
            print("✅ Gerçekçi bekleme süreleri")
            print("✅ Anti-automation script'leri")
            
            print("\n📄 İŞ AKIŞI:")
            print("1️⃣  Anti-Detection Edge WebDriver otomatik kurulur")
            print(f"2️⃣  {Config.DEFAULT_TAB_COUNT} gizli sekme açılır (bot algılama korumalı)")
            print("3️⃣  İnsan davranışı simülasyonu ile hedef siteye gidilir")
            print("4️⃣  CAPTCHA otomatik çözülür")
            print("5️⃣  Giriş bilgileri insan benzeri şekilde girilir")
            print("6️⃣  SMS doğrulama otomatik yapılır")
            print("7️⃣  Dashboard'a yönlendirilir")
            print("8️⃣  Rezervasyon işlemi başlatılır")
            print("9️⃣  Form alanları anti-detection ile doldurulur")
            print("🔟 Manuel müdahale gereken yerler bildirilir")
            
            print("\n" + "=" * 60)
            
            # Kullanıcı onayı
            print("⚠️ ÖNEMLİ UYARILAR:")
            print("• Bu bot eğitim ve test amaçlıdır")
            print("• Sorumlu kullanım yapınız")
            print("• API kredilerinizi kontrol edin")
            print("• İnternet bağlantınızın stabil olduğundan emin olun")
            print("• Anti-detection özellikler maksimum seviyede aktif")
            
            confirm = input("\nTüm bilgileri kontrol ettiniz ve devam etmek istiyor musunuz? (y/n): ").lower()
            if confirm != 'y':
                print("❌ İşlem kullanıcı tarafından iptal edildi.")
                return
            
            print(f"\n🚀 Anti-Detection bot başlatılıyor...\n")
            
            # 4. Ana işlem: Sekmeleri aç ve işle
            self.open_tabs()
            
            # 5. Süresiz bekle (kullanıcı Ctrl+C ile çıkana kadar)
            self.wait_indefinitely()
            
        except KeyboardInterrupt:
            print(f"\n⛔ Bot kullanıcı tarafından durduruldu (Ctrl+C)")
            self.close_all_tabs()
        except Exception as e:
            print(f"❌ Bot genel hatası: {str(e)}")
            print(f"📊 Hata detayları:")
            import traceback
            traceback.print_exc()
            self.close_all_tabs()

def main():
    """Ana fonksiyon"""
    print(">> Anti-Detection Edge Automation Bot v9.0")
    print(">> Bot Algılama Koruması: MAKSİMUM SEVİYE")
    print("=" * 60)
    
    try:
        bot = EdgeAutomationBot()
        bot.run()
    except Exception as e:
        print(f"❌ Bot başlatılırken kritik hata: {str(e)}")
        input("Enter tuşuna basarak çıkın...")
        sys.exit(1)

if __name__ == "__main__":
    main()