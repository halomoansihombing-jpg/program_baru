#!/usr/bin/env python3
"""
Setup script untuk LPM Website Universitas HKBP Nommensen
"""

import os
import sys
import subprocess
import getpass
from pathlib import Path

def print_header():
    print("=" * 60)
    print("LPM Website Setup - Universitas HKBP Nommensen")
    print("=" * 60)
    print()

def check_python_version():
    """Cek versi Python"""
    print("🔍 Checking Python version...")
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required!")
        sys.exit(1)
    print(f"✅ Python {sys.version.split()[0]} detected")

def install_dependencies():
    """Install Python dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        sys.exit(1)

def create_directories():
    """Buat direktori yang diperlukan"""
    print("\n📁 Creating directories...")
    directories = [
        "app/static/uploads",
        "app/static/uploads/news",
        "app/static/uploads/programs",
        "app/static/uploads/profile",
        "logs",
        "migrations"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✅ Created {directory}")

def create_env_file():
    """Buat file .env dari template"""
    print("\n⚙️  Setting up environment configuration...")
    
    if os.path.exists('.env'):
        print("⚠️  .env file already exists!")
        overwrite = input("Overwrite? (y/N): ").lower() == 'y'
        if not overwrite:
            print("✅ Skipping environment setup")
            return
    
    # Baca template
    with open('.env.example', 'r') as f:
        template = f.read()
    
    # Tanya user untuk konfigurasi penting
    print("\nPlease provide the following configuration:")
    
    secret_key = input("Secret Key (leave empty to generate): ").strip()
    if not secret_key:
        secret_key = os.urandom(32).hex()
    
    db_host = input("Database Host (default: localhost): ").strip() or "localhost"
    db_port = input("Database Port (default: 3306): ").strip() or "3306"
    db_name = input("Database Name (default: lpm_universitas_hkbp): ").strip() or "lpm_universitas_hkbp"
    db_user = input("Database Username (default: root): ").strip() or "root"
    db_pass = getpass.getpass("Database Password: ")
    
    # Replace placeholders
    env_content = template.replace(
        'SECRET_KEY=your-super-secret-key-here-change-this-in-production',
        f'SECRET_KEY={secret_key}'
    ).replace(
        'DATABASE_URL=mysql://root:password@localhost/lpm_universitas_hkbp',
        f'DATABASE_URL=mysql://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}'
    )
    
    # Write .env file
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Environment configuration created")

def setup_database():
    """Setup database"""
    print("\n🗄️  Setting up database...")
    
    try:
        import mysql.connector
    except ImportError:
        print("❌ mysql-connector-python not installed")
        print("Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "mysql-connector-python"])
        import mysql.connector
    
    # Baca konfigurasi dari .env
    from dotenv import load_dotenv
    load_dotenv()
    
    db_url = os.getenv('DATABASE_URL')
    if not db_url:
        print("❌ DATABASE_URL not found in .env")
        return
    
    # Parse database URL
    try:
        # Format: mysql://username:password@host:port/database
        import re
        match = re.match(r'mysql://([^:]+):([^@]+)@([^:]+):(\d+)/(.+)', db_url)
        if not match:
            print("❌ Invalid DATABASE_URL format")
            return
            
        username, password, host, port, database = match.groups()
        
        # Connect to MySQL
        conn = mysql.connector.connect(
            host=host,
            port=int(port),
            user=username,
            password=password
        )
        cursor = conn.cursor()
        
        # Create database if not exists
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
        print(f"✅ Database '{database}' created/verified")
        
        # Use database
        cursor.execute(f"USE {database}")
        
        # Execute schema
        with open('database_schema.sql', 'r') as f:
            schema = f.read()
            for statement in schema.split(';'):
                statement = statement.strip()
                if statement and not statement.startswith('--'):
                    try:
                        cursor.execute(statement)
                    except mysql.connector.Error as e:
                        print(f"⚠️  Warning: {e}")
        
        print("✅ Database schema imported")
        
        # Create admin user
        from werkzeug.security import generate_password_hash
        admin_password = generate_password_hash('admin123')
        
        cursor.execute("""
            INSERT IGNORE INTO users (username, email, password, role, is_active)
            VALUES ('admin', 'admin@lpm.university.ac.id', %s, 'admin', 1)
        """, (admin_password,))
        
        conn.commit()
        print("✅ Admin user created (username: admin, password: admin123)")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ Database setup failed: {e}")
        print("Please setup database manually")

def main():
    """Main setup function"""
    print_header()
    
    try:
        check_python_version()
        install_dependencies()
        create_directories()
        create_env_file()
        setup_database()
        
        print("\n" + "=" * 60)
        print("🎉 Setup completed successfully!")
        print("=" * 60)
        print("\nTo start the application:")
        print("  python run.py")
        print("\nDefault admin login:")
        print("  Username: admin")
        print("  Password: admin123")
        print("\nPlease change the default password after first login!")
        
    except KeyboardInterrupt:
        print("\n\n❌ Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()