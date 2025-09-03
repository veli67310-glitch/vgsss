# enhanced_main_bot.py - Fixed and Improved VFS Bot
import time
import sys
import platform
import random
import threading
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

try:
    from enhanced_config import EnhancedConfig as Config
    from webdriver_manager import EdgeDriverManager  
    from captcha_solver import CaptchaSolver
    from sms_handler import SMSHandler
    from anti_detection_form import FormFiller
    from navigation_handler import NavigationHandler
    from enhanced_features import (
        ProxyManager, AppointmentScanner, DatabaseManager,
        NotificationSystem, SessionManager, DateRangeSelector,
        AutoBooking, RateLimiter
    )
except ImportError as e:
    print(f"Import error: {e}")
    print("Ensure all Python files are in the same directory")
    sys.exit(1)

class EnhancedVFSBot:
    """Enhanced VFS Global Automation Bot with Maximum Stealth"""
    
    def __init__(self):
        self.drivers = []
        self.driver_manager = EdgeDriverManager()
        self.captcha_solver = CaptchaSolver()
        self.sms_handler = SMSHandler()
        self.form_filler = FormFiller()
        self.navigation_handler = NavigationHandler()
        
        # Enhanced features
        self.proxy_manager = ProxyManager()
        self.db_manager = DatabaseManager() if Config.DATABASE_ENABLED else None
        self.notification_system = NotificationSystem(Config)
        self.session_manager = SessionManager()
        self.rate_limiter = RateLimiter()
        
        # Thread management
        self.active_scanners = []
        self.stop_event = threading.Event()
        
        logging.info("Enhanced VFS Bot initialized")
    
    def check_requirements(self):
        """Check system requirements"""
        logging.info("Checking system requirements...")
        
        # Validate configuration
        validation = Config.validate_config()
        
        if not validation['valid']:
            logging.error("Configuration errors:")
            for error in validation['errors']:
                logging.error(f"  {error}")
            return False
        
        if validation['warnings']:
            logging.warning("Configuration warnings:")
            for warning in validation['warnings']:
                logging.warning(f"  {warning}")
        
        # Check Python modules
        missing_modules = []
        
        try:
            import selenium
            logging.info("Selenium module: Found")
        except ImportError:
            missing_modules.append("selenium")
            logging.error("Selenium module: Not found")
        
        try:
            import requests
            logging.info("Requests module: Found")
        except ImportError:
            missing_modules.append("requests")
            logging.error("Requests module: Not found")
        
        if missing_modules:
            logging.error(f"Missing modules: {', '.join(missing_modules)}")
            return False
        
        # System info
        system = platform.system()
        python_version = sys.version.split()[0]
        logging.info(f"Operating system: {system}")
        logging.info(f"Python version: {python_version}")
        
        return True
    
    def setup_components(self):
        """Setup components"""
        logging.info("Setting up components...")
        
        # Proxy management
        if Config.PROXY_ENABLED:
            self.proxy_manager.load_proxies()
            if not self.proxy_manager.proxies:
                logging.warning("Proxy list empty - Proxy usage disabled")
        
        # WebDriver setup
        if not self.driver_manager.setup_driver():
            logging.error("Edge WebDriver setup failed")
            return False
        
        return True
    
    def test_api_connections(self):
        """Test API connections"""
        logging.info("Testing API connections...")
        
        # CapSolver API test
        captcha_status = self.captcha_solver.test_api_connection()
        
        # SMS Gateway test
        sms_status = self.sms_handler.test_sms_gateway()
        
        # Notification tests
        if Config.TELEGRAM_BOT_TOKEN:
            telegram_test = self.notification_system.send_telegram_message("Test message")
            logging.info(f"Telegram: {'Active' if telegram_test else 'Failed'}")
        
        if Config.DISCORD_WEBHOOK:
            discord_test = self.notification_system.send_discord_message("Test message")
            logging.info(f"Discord: {'Active' if discord_test else 'Failed'}")
        
        return captcha_status or sms_status
    
    def process_single_tab(self, tab_number):
        """Enhanced single tab processing"""
        try:
            logging.info(f"Starting enhanced processing for tab {tab_number}")
            
            # Rate limiting control
            self.rate_limiter.wait_if_needed()
            
            # Create driver
            driver = self._create_enhanced_driver(tab_number)
            if not driver:
                return False
            
            self.drivers.append(driver)
            
            # Session restore attempt
            if Config.SESSION_RESTORE_ENABLED:
                if self.session_manager.restore_session(driver, tab_number):
                    logging.info(f"Tab {tab_number}: Session restored")
                else:
                    logging.info(f"Tab {tab_number}: New session started")
            
            # Database logging
            if self.db_manager:
                self.db_manager.log_session(tab_number, Config.EMAIL, "STARTED")
            
            # Main processing flow
            success = self._execute_enhanced_flow(driver, tab_number)
            
            # Save session
            if Config.SESSION_SAVE_ENABLED and success:
                self.session_manager.save_session(driver, tab_number)
            
            return success
            
        except Exception as e:
            logging.error(f"Tab {tab_number} processing error: {str(e)}")
            return False
    
    def _create_enhanced_driver(self, tab_number):
        """Enhanced driver creation with improved stealth"""
        try:
            # Setup proxy
            proxy_config = None
            if Config.PROXY_ENABLED:
                proxy = self.proxy_manager.get_next_proxy()
                if proxy:
                    proxy_config = {'proxy': proxy}
                    logging.info(f"Tab {tab_number}: Using proxy: {proxy}")
            
            # Create driver
            driver = self.driver_manager.create_driver()
            
            # Apply enhanced settings
            self._apply_enhanced_stealth_settings(driver, tab_number)
            
            return driver
            
        except Exception as e:
            logging.error(f"Driver creation error: {str(e)}")
            return None
    
    def _apply_enhanced_stealth_settings(self, driver, tab_number):
        """Apply enhanced stealth settings"""
        try:
            # Viewport size
            width, height = random.choice(Config.VIEWPORT_SIZES)
            driver.set_window_size(width, height)
            
            # Position
            x_pos = random.randint(0, 100)
            y_pos = random.randint(0, 100)
            driver.set_window_position(x_pos, y_pos)
            
            logging.info(f"Tab {tab_number}: Viewport: {width}x{height}, Position: ({x_pos},{y_pos})")
            
            # Advanced anti-detection script
            enhanced_script = """
            // Enhanced fingerprinting protection
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined,
            });
            
            // Performance API spoofing
            if (window.performance && window.performance.now) {
                const originalNow = window.performance.now;
                window.performance.now = function() {
                    return originalNow.call(this) + Math.random() * 0.1;
                };
            }
            
            // Battery API protection
            if (navigator.getBattery) {
                navigator.getBattery = function() {
                    return Promise.resolve({
                        charging: true,
                        chargingTime: 0,
                        dischargingTime: Infinity,
                        level: Math.random() * 0.3 + 0.7
                    });
                };
            }
            
            // Screen resolution spoofing
            const originalScreen = window.screen;
            Object.defineProperty(window, 'screen', {
                get: function() {
                    return {
                        ...originalScreen,
                        availWidth: originalScreen.width,
                        availHeight: originalScreen.height - 40
                    };
                }
            });
            
            // Canvas fingerprinting protection
            const originalToDataURL = HTMLCanvasElement.prototype.toDataURL;
            HTMLCanvasElement.prototype.toDataURL = function(type, quality) {
                const context = this.getContext('2d');
                const imageData = context.getImageData(0, 0, this.width, this.height);
                
                // Add subtle noise to canvas
                for (let i = 0; i < imageData.data.length; i += 4) {
                    imageData.data[i] += Math.floor(Math.random() * 5) - 2;
                    imageData.data[i + 1] += Math.floor(Math.random() * 5) - 2;
                    imageData.data[i + 2] += Math.floor(Math.random() * 5) - 2;
                }
                
                context.putImageData(imageData, 0, 0);
                return originalToDataURL.call(this, type, quality);
            };
            
            // WebGL fingerprinting protection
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
            
            // Timezone spoofing (Turkey)
            const originalGetTimezoneOffset = Date.prototype.getTimezoneOffset;
            Date.prototype.getTimezoneOffset = function() {
                return -180; // UTC+3 Turkey
            };
            
            // Language spoofing
            Object.defineProperty(navigator, 'languages', {
                get: () => ['tr-TR', 'tr', 'en-US', 'en']
            });
            
            Object.defineProperty(navigator, 'language', {
                get: () => 'tr-TR'
            });
            
            // Hardware concurrency spoofing
            Object.defineProperty(navigator, 'hardwareConcurrency', {
                get: () => Math.floor(Math.random() * 4) + 4
            });
            
            // Memory spoofing
            if (navigator.deviceMemory) {
                Object.defineProperty(navigator, 'deviceMemory', {
                    get: () => [4, 8, 16][Math.floor(Math.random() * 3)]
                });
            }
            
            // Plugin array spoofing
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
                ]
            });
            
            console.log('Enhanced anti-detection active');
            """
            
            driver.execute_script(enhanced_script)
            
        except Exception as e:
            logging.warning(f"Enhanced settings error: {str(e)}")
    
    def _execute_enhanced_flow(self, driver, tab_number):
        """Enhanced processing flow"""
        try:
            # 1. Site navigation
            if not self.navigation_handler.navigate_to_target_with_bypass(driver, tab_number):
                return False
            
            # 2. CAPTCHA solving
            self.captcha_solver.solve_turnstile(driver, tab_number)
            
            # 3. Login process
            if not self.navigation_handler.login_to_site(driver, tab_number):
                return False
            
            # 4. Main process
            return self._handle_main_process(driver, tab_number)
            
        except Exception as e:
            logging.error(f"Tab {tab_number}: Main flow error: {str(e)}")
            return False
    
    def _handle_main_process(self, driver, tab_number):
        """Main process management"""
        try:
            max_steps = 15
            current_step = 0
            
            # Start appointment scanner
            if Config.SCAN_ENABLED:
                scanner = AppointmentScanner(Config)
                scanner.start_continuous_scan(driver, tab_number)
                self.active_scanners.append(scanner)
            
            # Auto booking system
            auto_booking = AutoBooking(Config, self.notification_system)
            
            while current_step < max_steps and not self.stop_event.is_set():
                current_step += 1
                
                # Rate limiting
                self.rate_limiter.wait_if_needed()
                
                # Page status check
                page_status = self.navigation_handler.check_page_status(driver, tab_number)
                logging.info(f"Tab {tab_number}: Page status: {page_status}")
                
                if page_status == "sms_verification":
                    sms_result = self.sms_handler.handle_sms_verification(driver, tab_number)
                    if sms_result:
                        logging.info(f"Tab {tab_number}: SMS verification completed")
                    
                elif page_status == "dashboard":
                    logging.info(f"Tab {tab_number}: On dashboard page")
                    self.navigation_handler.handle_dashboard_navigation(driver, tab_number)
                
                elif page_status == "application_details":
                    logging.info(f"Tab {tab_number}: On application details page")
                    self.form_filler.handle_application_details(driver, tab_number)
                
                elif page_status == "personal_info":
                    logging.info(f"Tab {tab_number}: On personal info page")
                    personal_result = self.form_filler.handle_personal_information(driver, tab_number)
                    if personal_result:
                        logging.info(f"Tab {tab_number}: Personal info completed")
                        
                        # Start appointment selection
                        self._handle_appointment_selection(driver, tab_number, auto_booking)
                        break
                
                elif page_status == "appointment_selection":
                    success = self._handle_appointment_selection(driver, tab_number, auto_booking)
                    if success:
                        break
                
                elif page_status == "error_403":
                    logging.error(f"Tab {tab_number}: 403 Forbidden error detected")
                    retry_success = self.navigation_handler.navigate_to_target_with_bypass(driver, tab_number)
                    if not retry_success:
                        break
                
                # Wait between steps
                time.sleep(random.uniform(3, 8))
            
            return current_step > 0
            
        except Exception as e:
            logging.error(f"Main process error: {str(e)}")
            return False
    
    def _handle_appointment_selection(self, driver, tab_number, auto_booking):
        """Appointment selection handling"""
        try:
            logging.info(f"Tab {tab_number}: Starting appointment selection...")
            
            # Start date selector
            date_selector = DateRangeSelector(Config.PREFERRED_DATES)
            
            # Select optimal date
            if date_selector.select_optimal_date(driver, tab_number):
                logging.info(f"Tab {tab_number}: Date selected")
                
                # Check available slots
                time.sleep(3)
                scanner = AppointmentScanner(Config)
                available_slots = scanner._check_appointments(driver, tab_number)
                
                if available_slots:
                    logging.info(f"Tab {tab_number}: {len(available_slots)} slots found")
                    
                    # Send notification
                    self.notification_system.notify_appointment_found(tab_number, available_slots)
                    
                    # Try automatic booking
                    if Config.AUTO_BOOKING_ENABLED:
                        booking_success = auto_booking.attempt_booking(driver, available_slots, tab_number)
                        
                        if booking_success:
                            # Save to database
                            if self.db_manager:
                                for slot in available_slots[:1]:  # Save first slot
                                    self.db_manager.log_appointment(
                                        tab_number, slot.get('date'), slot.get('time'), 'BOOKED'
                                    )
                            
                            return True
                    else:
                        # Manual selection guide
                        self._guide_manual_appointment_selection(available_slots, tab_number)
                        return True
                
                else:
                    logging.info(f"Tab {tab_number}: No available slots found")
                    return False
            
            return False
            
        except Exception as e:
            logging.error(f"Appointment selection error: {str(e)}")
            return False
    
    def _guide_manual_appointment_selection(self, slots, tab_number):
        """Manual appointment selection guide"""
        logging.info(f"\nMANUAL APPOINTMENT SELECTION REQUIRED FOR TAB {tab_number}")
        logging.info(f"Available appointment slots:")
        
        for i, slot in enumerate(slots, 1):
            logging.info(f"   {i}. {slot.get('date')} - {slot.get('time')}")
        
        logging.info(f"Click on the most suitable appointment")
        logging.info(f"Waiting for selection within 10 minutes...")
    
    def open_enhanced_tabs(self, num_tabs=None):
        """Enhanced tab opening system"""
        if num_tabs is None:
            num_tabs = Config.DEFAULT_TAB_COUNT
        
        if num_tabs > Config.MAX_TAB_COUNT:
            logging.warning(f"Maximum {Config.MAX_TAB_COUNT} tabs can be opened")
            num_tabs = Config.MAX_TAB_COUNT
        
        logging.info(f"Opening {num_tabs} enhanced tabs...")
        logging.info("All bot detection protections active")
        
        successful_tabs = 0
        failed_tabs = 0
        
        for i in range(num_tabs):
            try:
                if i > 0:
                    # Delay between tabs
                    base_delay = Config.TAB_DELAY
                    actual_delay = random.uniform(base_delay * 0.8, base_delay * 1.2)
                    
                    logging.info(f"Waiting {actual_delay:.1f} seconds for tab {i+1}...")
                    logging.info(f"Progress: {i}/{num_tabs} completed")
                    
                    # Countdown
                    for countdown in range(int(actual_delay), 0, -1):
                        if countdown % 10 == 0 or countdown <= 5:
                            print(f"Remaining time: {countdown} seconds", end='\r')
                        time.sleep(1)
                    print()
                
                # Process tab
                success = self.process_single_tab(i + 1)
                
                if success:
                    logging.info(f"Tab {i + 1}: Enhanced processing completed")
                    successful_tabs += 1
                else:
                    logging.warning(f"Tab {i + 1}: Processing partially completed")
                    failed_tabs += 1
                
                # Failed attempt limit check
                if failed_tabs >= Config.MAX_FAILED_ATTEMPTS:
                    logging.warning("Maximum failed attempts reached")
                    logging.info(f"{Config.COOLDOWN_PERIOD} second cooldown...")
                    time.sleep(Config.COOLDOWN_PERIOD)
                    failed_tabs = 0  # Reset counter
                
            except Exception as e:
                logging.error(f"Tab {i + 1} opening error: {str(e)}")
                failed_tabs += 1
        
        logging.info("ENHANCED TAB OPENING PROCESS COMPLETED")
        logging.info(f"Successful tabs: {successful_tabs}/{num_tabs}")
        logging.info(f"Failed tabs: {failed_tabs}/{num_tabs}")
        logging.info(f"Total open tabs: {len(self.drivers)}")
        logging.info(f"Active scanners: {len(self.active_scanners)}")
        logging.info("All protection systems active")
        logging.info("Tabs will remain open - Press Ctrl+C to close")
        
        return successful_tabs
    
    def wait_indefinitely_enhanced(self):
        """Enhanced indefinite waiting system"""
        try:
            logging.info("\nEnhanced VFS bot continues active operation...")
            logging.info(f"Open tabs: {len(self.drivers)}")
            logging.info(f"Active scanners: {len(self.active_scanners)}")
            logging.info(f"Database: {'Active' if self.db_manager else 'Disabled'}")
            logging.info("Press Ctrl+C to stop")
            
            check_interval = 30  # Check every 30 seconds
            last_check = time.time()
            status_report_interval = 300  # Status report every 5 minutes
            last_status_report = time.time()
            
            while not self.stop_event.is_set():
                current_time = time.time()
                
                # Tab status check
                if current_time - last_check >= check_interval:
                    active_tabs = self._check_active_tabs()
                    
                    if active_tabs == 0:
                        logging.info("All tabs closed. Terminating bot.")
                        break
                    
                    last_check = current_time
                
                # Status report
                if current_time - last_status_report >= status_report_interval:
                    self._print_status_report()
                    last_status_report = current_time
                
                time.sleep(5)
                
        except KeyboardInterrupt:
            logging.info("\nBot stopped by user (Ctrl+C)")
            self._cleanup()
    
    def _check_active_tabs(self):
        """Check active tabs"""
        active_count = 0
        closed_indices = []
        
        for i, driver in enumerate(self.drivers):
            try:
                driver.current_url
                active_count += 1
            except Exception:
                closed_indices.append(i)
        
        # Remove closed tabs from list
        for i in reversed(closed_indices):
            try:
                self.drivers[i].quit()
            except:
                pass
            self.drivers.pop(i)
        
        if closed_indices:
            logging.warning(f"{len(closed_indices)} closed tabs detected")
        
        return active_count
    
    def _print_status_report(self):
        """Print status report"""
        try:
            active_tabs = len(self.drivers)
            active_scanners = len(self.active_scanners)
            
            logging.info(f"--- STATUS REPORT ({datetime.now().strftime('%H:%M:%S')}) ---")
            logging.info(f"Active tabs: {active_tabs}")
            logging.info(f"Active scanners: {active_scanners}")
            
            # Database statistics
            if self.db_manager:
                logging.info("Database connection: Active")
            
            # Memory usage (optional)
            try:
                import psutil
                process = psutil.Process()
                memory_mb = process.memory_info().rss / 1024 / 1024
                logging.info(f"Memory usage: {memory_mb:.1f} MB")
            except ImportError:
                pass
            
            logging.info("--- REPORT END ---")
            
        except Exception as e:
            logging.error(f"Status report error: {str(e)}")
    
    def _cleanup(self):
        """Cleanup operations"""
        logging.info("Starting cleanup operations...")
        
        # Set stop event
        self.stop_event.set()
        
        # Stop scanners
        for scanner in self.active_scanners:
            scanner.is_scanning = False
        
        # Close tabs
        self.close_all_tabs()
        
        logging.info("Cleanup completed.")
    
    def close_all_tabs(self):
        """Safely close all tabs"""
        logging.info("Closing all tabs...")
        
        closed_count = 0
        for i, driver in enumerate(self.drivers):
            try:
                # Save session
                if Config.SESSION_SAVE_ENABLED:
                    self.session_manager.save_session(driver, i + 1)
                
                driver.quit()
                closed_count += 1
                logging.info(f"Tab {i + 1} closed")
            except Exception as e:
                logging.error(f"Error closing tab {i + 1}: {str(e)}")
        
        self.drivers.clear()
        self.active_scanners.clear()
        
        logging.info(f"{closed_count} tabs successfully closed")
        logging.info("Enhanced VFS bot terminated.")
    
    def run_enhanced(self):
        """Enhanced main execution function"""
        try:
            logging.info("Starting Enhanced VFS Global Automation Bot...")
            logging.info("=" * 70)
            logging.info(f"Email: {Config.EMAIL}")
            logging.info(f"Password: {'*' * len(Config.PASSWORD)}")
            logging.info(f"Target Site: {Config.TARGET_URL}")
            logging.info(f"Phone: {Config.PHONE_NUMBER}")
            logging.info("Enhanced features: ACTIVE")
            logging.info("=" * 70)
            
            # 1. System checks
            if not self.check_requirements():
                input("Press Enter to exit...")
                return
            
            # 2. Component setup
            if not self.setup_components():
                user_input = input("\nDo you want to continue anyway? (y/n): ").lower()
                if user_input != 'y':
                    logging.info("Operation cancelled.")
                    return
            
            # 3. API checks
            self.test_api_connections()
            
            # 4. Feature list
            logging.info("ENHANCED BOT FEATURES:")
            logging.info("Basic features:")
            logging.info("- Edge incognito tabs")
            logging.info("- Automatic Edge WebDriver setup")
            logging.info("- Advanced CAPTCHA solver (CapSolver)")
            logging.info("- Smart SMS code detection")
            logging.info("- Automatic form filling")
            logging.info("- Anti-detection protection")
            
            logging.info("New enhanced features:")
            if Config.PROXY_ENABLED:
                logging.info("- Multi-proxy support and rotation")
            if Config.DATABASE_ENABLED:
                logging.info("- SQLite database logging system")
            if self._check_notifications():
                logging.info("- Telegram/Discord notification system")
            if Config.SCAN_ENABLED:
                logging.info("- Continuous appointment scanning system")
            if Config.AUTO_BOOKING_ENABLED:
                logging.info("- Automatic appointment booking system")
            if Config.SESSION_SAVE_ENABLED:
                logging.info("- Advanced session management")
            
            logging.info("- Rate limiting protection")
            logging.info("- Date range selection")
            logging.info("- Multi-thread management")
            logging.info("- Detailed status reporting")
            logging.info("- Advanced error recovery")
            
            # 5. User confirmation
            logging.info("IMPORTANT WARNINGS:")
            logging.info("• This bot is for educational and testing purposes")
            logging.info("• Use responsibly")
            logging.info("• Monitor your API credits")
            logging.info("• Ensure stable internet connection")
            logging.info("• All enhanced features active at maximum level")
            
            if Config.AUTO_BOOKING_ENABLED:
                logging.info("• AUTOMATIC APPOINTMENT BOOKING ACTIVE - Be careful!")
            
            confirm = input("\nHave you verified all information and want to continue? (y/n): ").lower()
            if confirm != 'y':
                logging.info("Operation cancelled by user.")
                return
            
            logging.info("Starting enhanced bot...")
            
            # 6. Main operation: Open and process enhanced tabs
            successful_tabs = self.open_enhanced_tabs()
            
            if successful_tabs > 0:
                # 7. Indefinite waiting (enhanced)
                self.wait_indefinitely_enhanced()
            else:
                logging.error("No tabs could be opened successfully.")
                
        except KeyboardInterrupt:
            logging.info("Bot stopped by user (Ctrl+C)")
            self._cleanup()
        except Exception as e:
            logging.error(f"Bot general error: {str(e)}")
            import traceback
            traceback.print_exc()
            self._cleanup()
    
    def _check_notifications(self):
        """Check notification systems"""
        config = Config.get_notification_config()
        return config['telegram']['enabled'] or config['discord']['enabled']

def main():
    """Main function"""
    logging.info("Enhanced VFS Global Automation Bot v10.0")
    logging.info("Maximum level bot detection protection + Enhanced features")
    logging.info("=" * 70)
    
    try:
        bot = EnhancedVFSBot()
        bot.run_enhanced()
    except Exception as e:
        logging.error(f"Critical error starting bot: {str(e)}")
        input("Press Enter to exit...")
        sys.exit(1)

if __name__ == "__main__":
    main()