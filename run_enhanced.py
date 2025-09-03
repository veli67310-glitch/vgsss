#!/usr/bin/env python3
# run_enhanced.py - Gelişmiş VFS Bot Çalıştırıcı

import sys
import os

# Konfigürasyon dosyası kontrolü
if not os.path.exists("user_config.py"):
    print("❌ user_config.py bulunamadı!")
    print("💡 Önce install.py çalıştırarak kurulum yapın")
    print("✏️ Sonra user_config.py dosyasını düzenleyin")
    input("Enter tuşuna basın...")
    sys.exit(1)

try:
    from enhanced_main_bot import main
    main()
except ImportError as e:
    print(f"❌ Import hatası: {e}")
    print("💡 Tüm dosyaların aynı klasörde olduğundan emin olun")
    input("Enter tuşuna basın...")
except Exception as e:
    print(f"❌ Beklenmeyen hata: {e}")
    input("Enter tuşuna basın...")
