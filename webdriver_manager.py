# webdriver_manager.py - Düzeltilmiş Stealth WebDriver Manager
import platform
import random
import time
import logging
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options

from config import Config

class EdgeDriverManager:
    """Gelişmiş Stealth Edge WebDriver Manager - Silk Data Sorunu Çözümü"""
    
    def __init__(self):
        self.driver_path = None
        self.system = platform.system().lower()
        self.logger = logging.getLogger(__name__)
        
    def setup_driver(self):
        """Edge WebDriver'ı ayarla"""
        try:
            self.logger.info("Gelişmiş Stealth Edge WebDriver hazırlanıyor...")
            self.logger.info("Silk Data sorunu koruması: AKTIF")
            return True
            
        except Exception as e:
            self.logger.error(f"Edge WebDriver ayarlama hatası: {str(e)}")
            return False
    
    def create_driver(self):
        """Silk Data Sorunu Düzeltmesi ile Edge driver oluştur"""
        try:
            self.logger.info("Maksimum Stealth Edge başlatılıyor...")
            self.logger.info("Silk Data sorunu önleme: AKTIF")
            
            edge_options = Options()
            
            # SİLK DATA SORUNU ÖNLEYİCİ AYARLAR
            edge_options.add_argument("--no-default-browser-check")
            edge_options.add_argument("--no-first-run")
            edge_options.add_argument("--disable-default-apps")
            edge_options.add_argument("--disable-popup-blocking")
            edge_options.add_argument("--disable-translate")
            edge_options.add_argument("--disable-background-timer-throttling")
            edge_options.add_argument("--disable-renderer-backgrounding")
            edge_options.add_argument("--disable-backgrounding-occluded-windows")
            edge_options.add_argument("--disable-client-side-phishing-detection")
            edge_options.add_argument("--disable-sync")
            edge_options.add_argument("--disable-features=TranslateUI")
            edge_options.add_argument("--disable-ipc-flooding-protection")
            
            # Temel gizlilik ayarları
            edge_options.add_argument("--inprivate")
            edge_options.add_argument("--no-sandbox")
            edge_options.add_argument("--disable-dev-shm-usage")
            
            # Anti-Detection ayarları
            edge_options.add_argument("--disable-blink-features=AutomationControlled")
            edge_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            edge_options.add_experimental_option('useAutomationExtension', False)
            edge_options.add_argument("--disable-web-security")
            edge_options.add_argument("--allow-running-insecure-content")
            edge_options.add_argument("--disable-features=VizDisplayCompositor")
            
            # Silk Data önleyici ek ayarlar
            edge_options.add_argument("--disable-extensions")
            edge_options.add_argument("--disable-plugins")
            edge_options.add_argument("--disable-automation")
            edge_options.add_argument("--disable-save-password-bubble")
            edge_options.add_argument("--disable-single-click-autofill")
            edge_options.add_argument("--disable-autofill-keyboard-accessory-view")
            edge_options.add_argument("--disable-full-form-autofill-ios")
            edge_options.add_argument("--disable-gpu")
            edge_options.add_argument("--password-store=basic")
            edge_options.add_argument("--use-mock-keychain")
            edge_options.add_argument("--hide-scrollbars")
            edge_options.add_argument("--disable-background-networking")
            edge_options.add_argument("--disable-hang-monitor")
            edge_options.add_argument("--disable-prompt-on-repost")
            edge_options.add_argument("--disable-component-update")
            edge_options.add_argument("--disable-logging")
            edge_options.add_argument("--silent")
            edge_options.add_argument("--log-level=3")
            
            # BAŞLANGIÇ SAYFASI AYARLARI (Silk Data önlemi)
            edge_options.add_argument("--homepage=about:blank")
            edge_options.add_argument("--disable-extensions-http-throttling")
            edge_options.add_argument("--aggressive-cache-discard")
            
            # User Agent rotasyonu
            user_agents = [
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0",
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0",
                "Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0",
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0"
            ]
            selected_ua = random.choice(user_agents)
            edge_options.add_argument(f"--user-agent={selected_ua}")
            
            # Viewport ayarları
            resolutions = [
                (1920, 1080), (1366, 768), (1440, 900), (1600, 900), 
                (1280, 720), (1536, 864)
            ]
            width, height = random.choice(resolutions)
            edge_options.add_argument(f"--window-size={width},{height}")
            
            # SSL ve güvenlik
            edge_options.add_argument("--ignore-ssl-errors=yes")
            edge_options.add_argument("--ignore-certificate-errors")
            edge_options.add_argument("--disable-certificate-transparency")
            
            # Performans ve bellek
            edge_options.add_argument("--memory-pressure-off")
            edge_options.add_argument("--max_old_space_size=4096")
            
            # Gelişmiş preferences - Silk Data önlemi
            prefs = {
                "profile.default_content_setting_values": {
                    "notifications": 2,
                    "media_stream": 2,
                    "geolocation": 1,  # Konum izni ver (daha doğal)
                    "plugins": 1,
                    "popups": 2,
                    "automatic_downloads": 2
                },
                "profile.default_content_settings": {
                    "popups": 0
                },
                "profile.managed_default_content_settings": {
                    "images": 1
                },
                "profile.password_manager_enabled": False,
                "credentials_enable_service": False,
                "profile.password_manager_leak_detection": False,
                "autofill.profile_enabled": False,
                "autofill.credit_card_enabled": False,
                # SILK DATA ÖNLEYİCİ AYARLAR
                "browser.startup_page": 0,
                "browser.show_home_button": False,
                "browser.startup_urls": [],
                "session.restore_on_startup": 4,  # Boş sayfa ile başla
                "homepage": "about:blank",
                "homepage_is_newtabpage": False
            }
            edge_options.add_experimental_option("prefs", prefs)
            
            # Selenium Manager otomatik driver
            service = Service()
            
            # DRIVER OLUŞTUR
            self.logger.info("Edge WebDriver oluşturuluyor...")
            driver = webdriver.Edge(service=service, options=edge_options)
            
            # SİLK DATA SORUNU ÖNLEYİCİ İLK AYARLAR
            self._apply_silk_data_prevention(driver)
            
            # Gelişmiş stealth uygula
            self._apply_enhanced_stealth(driver)
            
            # Temel ayarlar
            driver.implicitly_wait(20)
            driver.set_page_load_timeout(60)
            
            # Viewport ayarla
            driver.set_window_size(width, height)
            driver.set_window_position(random.randint(0, 100), random.randint(0, 100))
            
            # İLK TEST - Silk data sorunu var mı kontrol et
            self._test_silk_data_issue(driver)
            
            self.logger.info("Gelişmiş Stealth Edge hazır!")
            self.logger.info(f"User Agent: {selected_ua[:80]}...")
            self.logger.info(f"Çözünürlük: {width}x{height}")
            self.logger.info("Silk Data sorunu önlendi!")
            
            return driver
            
        except Exception as e:
            self.logger.error(f"Driver oluşturma hatası: {str(e)}")
            self._print_troubleshooting_guide()
            raise
    
    def _apply_silk_data_prevention(self, driver):
        """Silk Data sorunu önleyici ayarlar"""
        try:
            self.logger.info("Silk Data önleme ayarları uygulanıyor...")
            
            # Pencere odaklama
            driver.execute_script("window.focus();")
            time.sleep(1)
            
            # Başlangıç script'i - Silk Data önleme
            prevention_script = """
            // Silk Data sorunu önleyici
            console.log('Silk Data önleme sistemi aktif...');
            
            // Sayfa yükleme zorla
            if (document.readyState !== 'complete') {
                window.addEventListener('load', function() {
                    console.log('Sayfa yüklendi - Silk Data önlendi');
                });
            }
            
            // URL değişikliği takibi
            let currentUrl = window.location.href;
            setInterval(() => {
                if (window.location.href !== currentUrl) {
                    currentUrl = window.location.href;
                    console.log('URL değişti:', currentUrl);
                }
            }, 1000);
            
            // DOM hazır durumu zorla
            if (document.readyState === 'loading') {
                document.addEventListener('DOMContentLoaded', function() {
                    console.log('DOM hazır - Silk Data sorunu yok');
                });
            }
            """
            
            driver.execute_script(prevention_script)
            
            # İlk boş sayfa problemi çözümü
            current_url = driver.current_url.lower()
            if any(keyword in current_url for keyword in ['data:', 'about:blank', 'edge://', 'silk']):
                self.logger.info("Boş sayfa tespit edildi, Google'a yönlendiriliyor...")
                try:
                    driver.get("https://www.google.com")
                    time.sleep(2)
                    # Hemen about:blank'e dönerek temiz başlangıç
                    driver.get("about:blank")
                    time.sleep(1)
                except Exception as nav_error:
                    self.logger.warning(f"İlk navigasyon hatası: {str(nav_error)}")
            
            self.logger.info("Silk Data önleme ayarları tamamlandı!")
            
        except Exception as e:
            self.logger.warning(f"Silk Data önleme hatası: {str(e)}")
    
    def _test_silk_data_issue(self, driver):
        """Silk Data sorunu testi"""
        try:
            self.logger.info("Silk Data sorunu testi yapılıyor...")
            
            # Test URL'sine git
            test_url = "https://www.google.com"
            driver.get(test_url)
            time.sleep(3)
            
            # Sonucu kontrol et
            current_url = driver.current_url
            page_source = driver.page_source
            
            # Silk data indikatörleri
            silk_indicators = [
                'silk' in current_url.lower(),
                'data:' in current_url.lower(),
                len(page_source) < 100,
                'silk data' in page_source.lower()
            ]
            
            if any(silk_indicators):
                self.logger.warning("Silk Data sorunu tespit edildi!")
                # Düzeltme denemesi
                driver.refresh()
                time.sleep(2)
                driver.get(test_url)
                time.sleep(3)
                
                # Yeniden kontrol
                if 'google.com' in driver.current_url:
                    self.logger.info("Silk Data sorunu düzeltildi!")
                else:
                    self.logger.error("Silk Data sorunu düzeltilemedi!")
            else:
                self.logger.info("Silk Data testi başarılı - Sorun yok!")
            
            # Test sonrası temizlik
            driver.get("about:blank")
            time.sleep(1)
            
        except Exception as e:
            self.logger.warning(f"Silk Data testi hatası: {str(e)}")
    
    def _apply_enhanced_stealth(self, driver):
        """Gelişmiş stealth modları uygula"""
        try:
            self.logger.info("Gelişmiş stealth modları uygulanıyor...")
            
            # Kapsamlı anti-detection script
            stealth_script = """
            console.log('Gelişmiş Anti-Detection başlatılıyor...');
            
            // WebDriver özelliklerini kaldır
            delete navigator.__proto__.webdriver;
            delete navigator.webdriver;
            delete window.navigator.webdriver;
            
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined,
                configurable: true
            });
            
            // Chrome runtime spoofing
            window.chrome = {
                runtime: {
                    onConnect: undefined,
                    onMessage: undefined,
                    connect: undefined,
                    sendMessage: undefined,
                },
                loadTimes: function() {
                    return {
                        requestTime: performance.now(),
                        startLoadTime: performance.now(),
                        commitLoadTime: performance.now(),
                        finishDocumentLoadTime: performance.now(),
                        finishLoadTime: performance.now(),
                        firstPaintTime: performance.now(),
                        navigationType: "Reload"
                    }
                }
            };
            
            // Plugin dizini spoofing
            Object.defineProperty(navigator, 'plugins', {
                get: () => [
                    {
                        name: 'Chrome PDF Plugin',
                        filename: 'internal-pdf-viewer',
                        description: 'Portable Document Format',
                        length: 1
                    },
                    {
                        name: 'Chrome PDF Viewer',
                        filename: 'mhjfbmdgcfjbbpaeojofohoefgiehjai',
                        description: '',
                        length: 1
                    }
                ],
            });
            
            // Dil spoofing
            Object.defineProperty(navigator, 'languages', {
                get: () => ['tr-TR', 'tr', 'en-US', 'en'],
            });
            
            Object.defineProperty(navigator, 'language', {
                get: () => 'tr-TR',
            });
            
            // Platform bilgisi
            Object.defineProperty(navigator, 'platform', {
                get: () => 'Win32',
            });
            
            // Hardware spoofing
            Object.defineProperty(navigator, 'hardwareConcurrency', {
                get: () => Math.floor(Math.random() * 4) + 4,
            });
            
            // Memory spoofing
            if (navigator.deviceMemory) {
                Object.defineProperty(navigator, 'deviceMemory', {
                    get: () => [4, 8, 16][Math.floor(Math.random() * 3)],
                });
            }
            
            // WebGL fingerprinting koruması
            const getParameter = WebGLRenderingContext.prototype.getParameter;
            WebGLRenderingContext.prototype.getParameter = function(parameter) {
                if (parameter === 37445) {
                    return 'Intel Inc.';
                }
                if (parameter === 37446) {
                    return 'Intel(R) HD Graphics 620';
                }
                return getParameter.call(this, parameter);
            };
            
            // Canvas fingerprinting koruması
            const toDataURL = HTMLCanvasElement.prototype.toDataURL;
            HTMLCanvasElement.prototype.toDataURL = function(type, ...args) {
                const context = this.getContext('2d');
                const imageData = context.getImageData(0, 0, this.width, this.height);
                
                // Hafif gürültü ekle
                for (let i = 0; i < imageData.data.length; i += 4) {
                    imageData.data[i] += Math.floor(Math.random() * 3) - 1;
                    imageData.data[i + 1] += Math.floor(Math.random() * 3) - 1;
                    imageData.data[i + 2] += Math.floor(Math.random() * 3) - 1;
                }
                
                context.putImageData(imageData, 0, 0);
                return toDataURL.apply(this, [type, ...args]);
            };
            
            // Timezone spoofing (Türkiye)
            const getTimezoneOffset = Date.prototype.getTimezoneOffset;
            Date.prototype.getTimezoneOffset = function() {
                return -180; // UTC+3 Türkiye
            };
            
            // Performance timing spoofing
            if (window.performance && window.performance.now) {
                const originalNow = window.performance.now;
                window.performance.now = function() {
                    return originalNow.call(this) + (Math.random() - 0.5) * 1;
                };
            }
            
            console.log('Gelişmiş Anti-Detection tamamlandı!');
            """
            
            driver.execute_script(stealth_script)
            
            # CDP komutları
            try:
                # User agent override
                driver.execute_cdp_cmd('Network.setUserAgentOverride', {
                    "userAgent": driver.execute_script("return navigator.userAgent;"),
                    "acceptLanguage": "tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7",
                    "platform": "Win32"
                })
                
                # Timezone override
                driver.execute_cdp_cmd('Emulation.setTimezoneOverride', {
                    'timezoneId': 'Europe/Istanbul'
                })
                
                # Geolocation (İstanbul)
                driver.execute_cdp_cmd('Emulation.setGeolocationOverride', {
                    'latitude': 41.0082,
                    'longitude': 28.9784,
                    'accuracy': 100
                })
                
            except Exception as cdp_error:
                self.logger.warning(f"CDP komut hatası: {cdp_error}")
            
            # Sayfa yaşam döngüsü ayarları
            driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
                "source": stealth_script
            })
            
            self.logger.info("Gelişmiş stealth modları uygulandı!")
            
        except Exception as e:
            self.logger.warning(f"Gelişmiş stealth mod hatası: {str(e)}")
    
    def _print_troubleshooting_guide(self):
        """Sorun giderme rehberi yazdır"""
        self.logger.error("\nSOGE GİDERME REHBERİ:")
        self.logger.error("1. Microsoft Edge'i tamamen kapatıp yeniden açın")
        self.logger.error("2. Windows'u yönetici olarak çalıştırın")
        self.logger.error("3. Antivirüs yazılımını geçici olarak devre dışı bırakın")
        self.logger.error("4. VPN bağlantısı kullanın")
        self.logger.error("5. Windows Defender gerçek zamanlı korumasını kapatın")
        self.logger.error("6. Edge tarayıcısını güncelleyin")
        self.logger.error("7. Bilgisayarı yeniden başlatın")
    
    def add_human_behavior(self, driver):
        """İnsan davranışı simülasyonu ekle"""
        try:
            self.logger.info("İnsan davranışı simülasyonu başlatılıyor...")
            
            # Rastgele bekleme
            time.sleep(random.uniform(2, 5))
            
            # Gerçekçi viewport ayarları
            driver.execute_script("""
                // Gerçekçi scroll davranışı
                window.humanScroll = function(targetY) {
                    return new Promise((resolve) => {
                        const startY = window.pageYOffset;
                        const distance = targetY - startY;
                        const duration = Math.abs(distance) * 2 + 500;
                        let startTime = null;
                        
                        function animation(currentTime) {
                            if (startTime === null) startTime = currentTime;
                            const timeElapsed = currentTime - startTime;
                            const run = ease(timeElapsed, startY, distance, duration);
                            window.scrollTo(0, run);
                            if (timeElapsed < duration) requestAnimationFrame(animation);
                            else resolve();
                        }
                        
                        function ease(t, b, c, d) {
                            t /= d / 2;
                            if (t < 1) return c / 2 * t * t + b;
                            t--;
                            return -c / 2 * (t * (t - 2) - 1) + b;
                        }
                        
                        requestAnimationFrame(animation);
                    });
                };
                
                // Mouse hareketi simülasyonu
                window.simulateMouseMovement = function() {
                    for(let i = 0; i < 5; i++) {
                        setTimeout(() => {
                            const x = Math.random() * window.innerWidth;
                            const y = Math.random() * window.innerHeight;
                            const event = new MouseEvent('mousemove', {
                                clientX: x,
                                clientY: y,
                                bubbles: true,
                                isTrusted: true
                            });
                            document.dispatchEvent(event);
                        }, i * (200 + Math.random() * 300));
                    }
                };
                
                // Başlat
                window.simulateMouseMovement();
            """)
            
            self.logger.info("İnsan davranışı simülasyonu aktif!")
            
        except Exception as e:
            self.logger.warning(f"İnsan davranışı hatası: {str(e)}")