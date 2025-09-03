#!/usr/bin/env python3
# run.py - Ana çalıştırma scripti
"""
Anti-Detection VFS Global Automation Bot
Maksimum seviye bot algılama koruması ile
"""

import sys
import os

# Mevcut dizini Python path'ine ekle
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

def main():
    """Ana çalıştırma fonksiyonu"""
    try:
        # Ana bot'u import et ve çalıştır
        from main_bot import main as run_bot
        run_bot()
        
    except ImportError as e:
        print(f"[HATA] Import hatası: {str(e)}")
        print("Gerekli dosyaların mevcut dizinde olduğundan emin olun:")
        required_files = [
            'main_bot.py', 'config.py', 'webdriver_manager.py',
            'captcha_solver.py', 'sms_handler.py', 'anti_detection_form.py',
            'navigation_handler.py'
        ]
        
        for file in required_files:
            if os.path.exists(file):
                print(f"[OK] {file}")
            else:
                print(f"[EKSIK] {file} - EKSIK!")
        
        input("\nEnter tuşuna basarak çıkın...")
        
    except KeyboardInterrupt:
        print("\n[DURDUR] Program kullanıcı tarafından durduruldu")
        
    except Exception as e:
        print(f"[HATA] Beklenmeyen hata: {str(e)}")
        input("Enter tuşuna basarak çıkın...")

if __name__ == "__main__":
    print(">> VFS Global Anti-Detection Bot v9.0")
    print(">> Maksimum seviye bot algılama koruması")
    print("=" * 50)
    main()