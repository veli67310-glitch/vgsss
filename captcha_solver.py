# captcha_solver.py - CAPTCHA çözme modülü
import time
import requests
from selenium.webdriver.common.by import By
from config import Config

class CaptchaSolver:
    """Turnstile CAPTCHA çözücü sınıfı"""
    
    def __init__(self):
        self.api_key = Config.CAPSOLVER_API_KEY
        self.api_url = Config.CAPSOLVER_API_URL
    
    def solve_turnstile(self, driver, tab_number):
        """Turnstile CAPTCHA'yı çöz"""
        try:
            print(f"🔍 Sekme {tab_number}: Turnstile CAPTCHA kontrolü...")
            
            # Sayfanın yüklenmesini bekle
            time.sleep(3)
            
            # Turnstile elementini bul
            turnstile_element, site_key = self._find_turnstile_element(driver)
            
            if not turnstile_element:
                print(f"✅ Sekme {tab_number}: Turnstile CAPTCHA bulunamadı")
                return True
                
            if not site_key:
                print(f"⚠️ Sekme {tab_number}: Site key bulunamadı")
                return False
            
            print(f"🎯 Sekme {tab_number}: Turnstile bulundu! Site Key: {site_key[:20]}...")
            
            # CapSolver ile çöz
            solution = self._solve_with_capsolver(driver.current_url, site_key, tab_number)
            
            if solution:
                # Çözümü enjekte et
                success = self._inject_solution(driver, solution, tab_number)
                if success:
                    print(f"✅ Sekme {tab_number}: Turnstile CAPTCHA başarıyla çözüldü!")
                    return True
                else:
                    print(f"❌ Sekme {tab_number}: Çözüm enjekte edilemedi")
                    return False
            else:
                print(f"❌ Sekme {tab_number}: CAPTCHA çözülemedi")
                return False
                
        except Exception as e:
            print(f"❌ Sekme {tab_number}: CAPTCHA çözüm hatası: {str(e)}")
            return False
    
    def _find_turnstile_element(self, driver):
        """Turnstile elementini ve site key'i bul"""
        turnstile_selectors = [
            "iframe[src*='challenges.cloudflare.com']",
            "iframe[src*='turnstile']",
            "div[data-sitekey]",
            ".cf-turnstile",
            "#cf-turnstile",
            "[data-callback]",
            "iframe[title*='turnstile']"
        ]
        
        for selector in turnstile_selectors:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements:
                    element = elements[0]
                    
                    # Site key'i al
                    site_key = (element.get_attribute("data-sitekey") or
                               element.get_attribute("data-site-key"))
                    
                    if not site_key and "iframe" in selector:
                        src = element.get_attribute("src")
                        if src and "sitekey=" in src:
                            site_key = src.split("sitekey=")[1].split("&")[0]
                    
                    if site_key:
                        return element, site_key
                        
            except Exception:
                continue
        
        # Sayfa içeriğinde turnstile var mı kontrol et
        try:
            page_source = driver.page_source.lower()
            if any(keyword in page_source for keyword in ['turnstile', 'cloudflare', 'cf-turnstile']):
                print("⚠️ Turnstile tespit edildi ama element bulunamadı")
                time.sleep(5)
                return None, None
        except Exception:
            pass
        
        return None, None
    
    def _solve_with_capsolver(self, page_url, site_key, tab_number):
        """CapSolver API ile çöz"""
        try:
            print(f"🌐 Sekme {tab_number}: CapSolver API'ye istek gönderiliyor...")
            
            # Task oluştur
            task_data = {
                "clientKey": self.api_key,
                "task": {
                    "type": "AntiTurnstileTaskProxyLess",
                    "websiteURL": page_url,
                    "websiteKey": site_key,
                    "metadata": {
                        "action": "login",
                        "cdata": ""
                    }
                }
            }
            
            # Task oluşturma isteği
            create_response = requests.post(
                f"{self.api_url}/createTask",
                json=task_data,
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if create_response.status_code != 200:
                print(f"❌ Sekme {tab_number}: API HTTP hatası: {create_response.status_code}")
                return None
            
            create_result = create_response.json()
            
            if create_result.get("errorId", 1) != 0:
                error_msg = create_result.get('errorDescription', 'Bilinmeyen hata')
                print(f"❌ Sekme {tab_number}: CapSolver hata: {error_msg}")
                return None
            
            task_id = create_result.get("taskId")
            if not task_id:
                print(f"❌ Sekme {tab_number}: Task ID alınamadı")
                return None
            
            print(f"🆔 Sekme {tab_number}: Task oluşturuldu: {task_id}")
            
            # Çözüm bekle
            return self._wait_for_solution(task_id, tab_number)
            
        except Exception as e:
            print(f"❌ Sekme {tab_number}: CapSolver API hatası: {str(e)}")
            return None
    
    def _wait_for_solution(self, task_id, tab_number):
        """Çözüm için bekle"""
        max_attempts = Config.CAPTCHA_TIMEOUT // 2  # 2 saniye aralıklarla
        
        for attempt in range(max_attempts):
            time.sleep(2)
            
            get_result_data = {
                "clientKey": self.api_key,
                "taskId": task_id
            }
            
            try:
                result_response = requests.post(
                    f"{self.api_url}/getTaskResult",
                    json=get_result_data,
                    headers={"Content-Type": "application/json"},
                    timeout=15
                )
                
                if result_response.status_code != 200:
                    if attempt % 10 == 0:
                        print(f"⚠️ Sekme {tab_number}: API yanıt hatası: {result_response.status_code}")
                    continue
                
                result = result_response.json()
                status = result.get("status", "")
                
                if status == "ready":
                    solution = result.get("solution", {}).get("token")
                    if solution:
                        print(f"🎉 Sekme {tab_number}: CAPTCHA çözüldü!")
                        return solution
                    else:
                        print(f"❌ Sekme {tab_number}: Token alınamadı")
                        return None
                        
                elif status == "processing":
                    if attempt % 10 == 0:
                        elapsed = attempt * 2
                        total = max_attempts * 2
                        print(f"⏳ Sekme {tab_number}: CAPTCHA çözülüyor... ({elapsed}s/{total}s)")
                    continue
                    
                elif status == "failed":
                    error_msg = result.get("errorDescription", "Çözüm başarısız")
                    print(f"❌ Sekme {tab_number}: CAPTCHA çözüm hatası: {error_msg}")
                    return None
                    
                else:
                    if attempt % 15 == 0:
                        print(f"⚠️ Sekme {tab_number}: Beklenmeyen durum: {status}")
                    continue
                    
            except requests.exceptions.Timeout:
                if attempt % 10 == 0:
                    print(f"⏰ Sekme {tab_number}: API timeout, yeniden deneniyor...")
                continue
            except Exception as e:
                if attempt % 10 == 0:
                    print(f"❌ Sekme {tab_number}: API istek hatası: {str(e)}")
                continue
        
        print(f"⏰ Sekme {tab_number}: CAPTCHA çözüm zaman aşımı")
        return None
    
    def _inject_solution(self, driver, solution_token, tab_number):
        """Çözümü sayfaya enjekte et"""
        try:
            print(f"💉 Sekme {tab_number}: Çözüm enjekte ediliyor...")
            
            inject_script = f"""
            try {{
                console.log('Turnstile token enjeksiyonu başlatıldı...');
                
                // 1. Hidden input alanlarını bul ve doldur
                const inputs = document.querySelectorAll('input[name="cf-turnstile-response"], input[name="g-recaptcha-response"]');
                let inputsSet = 0;
                inputs.forEach(input => {{
                    input.value = "{solution_token}";
                    input.dispatchEvent(new Event('change', {{ bubbles: true }}));
                    inputsSet++;
                }});
                
                // 2. Turnstile div'ini bul
                const turnstileDiv = document.querySelector('[data-sitekey]') || 
                                   document.querySelector('.cf-turnstile') || 
                                   document.querySelector('#cf-turnstile') ||
                                   document.querySelector('iframe[src*="turnstile"]')?.parentElement;
                
                // 3. Callback fonksiyonlarını tetikle
                if (window.turnstileCallback) {{
                    window.turnstileCallback("{solution_token}");
                }}
                
                if (window.onTurnstileCallback) {{
                    window.onTurnstileCallback("{solution_token}");
                }}
                
                // 4. Event'leri dispatch et
                if (turnstileDiv) {{
                    const events = [
                        new CustomEvent('turnstile-success', {{ detail: {{ token: "{solution_token}" }} }}),
                        new CustomEvent('cf-turnstile-success', {{ detail: {{ token: "{solution_token}" }} }}),
                        new Event('change', {{ bubbles: true }}),
                        new Event('input', {{ bubbles: true }})
                    ];
                    
                    events.forEach(event => turnstileDiv.dispatchEvent(event));
                }}
                
                // 5. Form'lara hidden input ekle
                const forms = document.querySelectorAll('form');
                let formsUpdated = 0;
                forms.forEach(form => {{
                    let hiddenInput = form.querySelector('input[name="cf-turnstile-response"]');
                    if (!hiddenInput) {{
                        hiddenInput = document.createElement('input');
                        hiddenInput.type = 'hidden';
                        hiddenInput.name = 'cf-turnstile-response';
                        form.appendChild(hiddenInput);
                    }}
                    hiddenInput.value = "{solution_token}";
                    formsUpdated++;
                }});
                
                // 6. Global değişkenleri ayarla
                window.turnstileToken = "{solution_token}";
                window.cfTurnstileResponse = "{solution_token}";
                
                console.log('Token enjekte edildi - Inputs: ' + inputsSet + ', Forms: ' + formsUpdated);
                return {{
                    success: true,
                    inputsSet: inputsSet,
                    formsUpdated: formsUpdated,
                    turnstileFound: !!turnstileDiv
                }};
                
            }} catch(error) {{
                console.error('Turnstile enjeksiyon hatası:', error);
                return {{ success: false, error: error.message }};
            }}
            """
            
            result = driver.execute_script(inject_script)
            
            # Sonucu kontrol et
            if isinstance(result, dict) and result.get('success'):
                print(f"✅ Sekme {tab_number}: Token başarıyla enjekte edildi")
                print(f"   📊 {result.get('inputsSet', 0)} input, {result.get('formsUpdated', 0)} form güncellendi")
                
                # Kısa bekleme
                time.sleep(2)
                
                # Doğrulama
                verify_script = """
                const inputs = document.querySelectorAll('input[name="cf-turnstile-response"]');
                return {
                    hasInputs: inputs.length > 0,
                    inputValue: inputs.length > 0 ? inputs[0].value : '',
                    globalToken: window.turnstileToken || '',
                    ready: inputs.length > 0 && inputs[0].value.length > 0
                };
                """
                
                verification = driver.execute_script(verify_script)
                
                if verification and verification.get('ready'):
                    print(f"✅ Sekme {tab_number}: Token doğrulandı")
                    return True
                else:
                    print(f"⚠️ Sekme {tab_number}: Token doğrulama başarısız")
                    return False
                    
            else:
                error_msg = result.get('error', 'Bilinmeyen hata') if isinstance(result, dict) else str(result)
                print(f"❌ Sekme {tab_number}: Token enjeksiyon hatası: {error_msg}")
                return False
                
        except Exception as e:
            print(f"❌ Sekme {tab_number}: Token enjeksiyon genel hatası: {str(e)}")
            return False
    
    def test_api_connection(self):
        """CapSolver API bağlantısını test et"""
        try:
            response = requests.get(
                f"{self.api_url}/getBalance",
                json={"clientKey": self.api_key},
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get("errorId") == 0:
                    balance = result.get("balance", 0)
                    print(f"✅ CapSolver API: Aktif (Bakiye: ${balance})")
                    return True
                else:
                    error_msg = result.get('errorDescription', 'Bilinmeyen hata')
                    print(f"⚠️ CapSolver API: {error_msg}")
                    return False
            else:
                print(f"⚠️ CapSolver API: HTTP {response.status_code}")
                return False
                
        except Exception as e:
            print(f"⚠️ CapSolver API: Bağlantı hatası - {str(e)}")
            return False