# enhanced_installer.py - Fixed Enhanced Installation Script
import subprocess
import sys
import os
import sqlite3
import platform

def install_requirements():
    """Install required Python packages"""
    print("Installing required Python packages...")
    
    packages = [
        "selenium>=4.15.0",
        "requests>=2.31.0",
        "webdriver-manager>=4.0.0"
    ]
    
    for package in packages:
        print(f"Installing: {package}")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package, "--upgrade"])
            print(f"Successfully installed {package}")
        except subprocess.CalledProcessError as e:
            print(f"Error installing {package}: {e}")
            return False
    
    return True

def create_directories():
    """Create required directories"""
    directories = ["webdriver", "sessions", "logs", "data"]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created {directory} directory")

def create_config_template():
    """Create configuration template"""
    config_template = '''# user_config.py - User Configuration
# Fill this file with your actual credentials

# REQUIRED: Login credentials
EMAIL = "your-email@example.com"        # Replace with your actual email
PASSWORD = "your-password"              # Replace with your actual password
PHONE_NUMBER = "+90XXXXXXXXXX"          # Replace with your actual phone number

# REQUIRED: CapSolver API (for CAPTCHA solving)
CAPSOLVER_API_KEY = "your-capsolver-api-key"  # Get from capsolver.com

# OPTIONAL: SMS Gateway settings (for automatic SMS reception)
SMS_USERNAME = "your-sms-username"      # SMS gateway username
SMS_PASSWORD = "your-sms-password"      # SMS gateway password

# OPTIONAL: Notification systems
TELEGRAM_BOT_TOKEN = ""                 # Telegram bot token
TELEGRAM_CHAT_ID = ""                   # Telegram chat ID
DISCORD_WEBHOOK = ""                    # Discord webhook URL

# OPTIONAL: Proxy settings
PROXY_LIST = [
    # Format: "ip:port" or "ip:port:username:password"
    # "127.0.0.1:8080",
    # "proxy1.example.com:3128:username:password",
]

# OPTIONAL: Appointment preferences
PREFERRED_DATES = [
    # Format: "YYYY-MM-DD"
    # "2024-12-25",
    # "2024-12-26",
]

# Advanced settings
AUTO_BOOKING_ENABLED = False            # Set to True to enable automatic booking
SCAN_ENABLED = True                     # Continuous appointment scanning
PROXY_ENABLED = False                   # Enable proxy usage
DATABASE_ENABLED = True                 # Enable database logging
SESSION_SAVE_ENABLED = True            # Enable session saving

# INSTRUCTIONS:
# 1. Replace all "your-..." placeholders with actual values
# 2. Get CapSolver API key from capsolver.com (required for CAPTCHA solving)
# 3. Configure SMS gateway if you want automatic SMS reception
# 4. Set up Telegram/Discord for notifications (optional)
# 5. Add proxy list if needed (optional)
# 6. Set preferred appointment dates (optional)
'''
    
    if not os.path.exists("user_config.py"):
        with open("user_config.py", "w", encoding="utf-8") as f:
            f.write(config_template)
        print("Created user_config.py template")
        print("IMPORTANT: Edit user_config.py with your actual credentials!")

def create_requirements_file():
    """Create requirements.txt file"""
    requirements_content = '''# requirements.txt - Required Python modules
selenium>=4.15.0
requests>=2.31.0
webdriver-manager>=4.0.0
urllib3>=1.26.0
certifi>=2023.0.0

# Platform specific
pywin32>=306; sys_platform == "win32"

# Optional packages
packaging>=21.0
'''
    
    with open("requirements.txt", "w") as f:
        f.write(requirements_content)
    print("Created requirements.txt")

def initialize_database():
    """Initialize database"""
    try:
        conn = sqlite3.connect("vfs_bot.db")
        cursor = conn.cursor()
        
        # Sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tab_number INTEGER,
                email TEXT,
                status TEXT,
                start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_activity TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                success_steps TEXT
            )
        ''')
        
        # Appointments table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tab_number INTEGER,
                date TEXT,
                time TEXT,
                status TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Logs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tab_number INTEGER,
                level TEXT,
                message TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
        print("Database successfully created")
        
    except Exception as e:
        print(f"Error creating database: {str(e)}")

def create_run_script():
    """Create run script"""
    run_script = '''#!/usr/bin/env python3
# run_enhanced.py - Enhanced VFS Bot Runner

import sys
import os

# Check for configuration file
if not os.path.exists("user_config.py"):
    print("ERROR: user_config.py not found!")
    print("Please run enhanced_installer.py first")
    print("Then edit user_config.py with your credentials")
    input("Press Enter to continue...")
    sys.exit(1)

try:
    from enhanced_main_bot import main
    main()
except ImportError as e:
    print(f"Import error: {e}")
    print("Make sure all files are in the same directory")
    input("Press Enter to continue...")
except Exception as e:
    print(f"Unexpected error: {e}")
    input("Press Enter to continue...")
'''
    
    with open("run_enhanced.py", "w", encoding="utf-8") as f:
        f.write(run_script)
    print("Created run_enhanced.py")

def check_system_compatibility():
    """Check system compatibility"""
    print("Checking system compatibility...")
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print(f"WARNING: Python {python_version.major}.{python_version.minor} detected")
        print("Python 3.8+ is recommended")
    else:
        print(f"Python {python_version.major}.{python_version.minor}: OK")
    
    # Check OS
    system = platform.system()
    print(f"Operating System: {system}")
    
    # Check available memory
    try:
        import psutil
        memory = psutil.virtual_memory()
        memory_gb = memory.total / (1024**3)
        print(f"Available Memory: {memory_gb:.1f} GB")
        if memory_gb < 4:
            print("WARNING: Less than 4GB RAM detected. Bot may run slowly.")
    except ImportError:
        print("Memory check skipped (psutil not available)")
    
    return True

def main():
    """Main installation function"""
    print("=" * 60)
    print("Enhanced VFS Bot Installation Script v10.0")
    print("=" * 60)
    
    print("1/7 Checking system compatibility...")
    check_system_compatibility()
    
    print("\n2/7 Installing Python packages...")
    if not install_requirements():
        print("Package installation failed. Please check your internet connection.")
        return
    
    print("\n3/7 Creating directories...")
    create_directories()
    
    print("\n4/7 Creating configuration files...")
    create_config_template()
    create_requirements_file()
    
    print("\n5/7 Initializing database...")
    initialize_database()
    
    print("\n6/7 Creating run script...")
    create_run_script()
    
    print("\n7/7 Finalizing installation...")
    
    print("\n" + "=" * 60)
    print("INSTALLATION COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    
    print("\nNEXT STEPS:")
    print("1. Open user_config.py")
    print("2. Replace all placeholders with your actual credentials:")
    print("   - EMAIL and PASSWORD (required)")
    print("   - PHONE_NUMBER (required)")
    print("   - CAPSOLVER_API_KEY (required for CAPTCHA solving)")
    print("   - SMS_USERNAME and SMS_PASSWORD (optional)")
    print("3. Configure optional settings:")
    print("   - Telegram/Discord notifications")
    print("   - Proxy list")
    print("   - Appointment preferences")
    print("4. Run: python run_enhanced.py")
    
    print("\nCREATED FILES AND DIRECTORIES:")
    files = [
        "user_config.py (EDIT THIS FILE!)",
        "requirements.txt", 
        "run_enhanced.py",
        "vfs_bot.db",
        "webdriver/",
        "sessions/",
        "logs/",
        "data/"
    ]
    
    for file in files:
        print(f"   {file}")
    
    print("\nHELP AND SUPPORT:")
    print("- Get CapSolver API key from: capsolver.com")
    print("- For Telegram bot setup: @BotFather")
    print("- For Discord webhooks: Discord Server Settings > Integrations")
    print("- Proxy usage is optional but recommended")
    
    print("\nIMPORTANT WARNINGS:")
    print("- This bot is for educational/testing purposes only")
    print("- Monitor your API credits")
    print("- Use responsibly")
    print("- Ensure stable internet connection")
    
    print("\nERROR TROUBLESHOOTING:")
    print("- If imports fail: pip install -r requirements.txt")
    print("- If Edge driver fails: Update Microsoft Edge browser")
    print("- If bot detection occurs: Use proxy and reduce frequency")
    
    input("\nInstallation complete. Press Enter to continue...")

if __name__ == "__main__":
    main()