# LPM Universitas HKBP Nommensen Pematangsiantar

Website resmi Lembaga Penjaminan Mutu (LPM) Universitas HKBP Nommensen Pematangsiantar yang dikembangkan dengan Flask dan MySQL.

## 🌟 Fitur Utama

### 1. **Tampilan User (Frontend)**
- ✅ Landing page dengan animasi CSS modern
- ✅ Hero section dengan efek parallax
- ✅ Berita dan pengumuman terkini
- ✅ Program kerja LPM
- ✅ Profil LPM (Visi, Misi, Tujuan)
- ✅ Form kontak dengan validasi
- ✅ Desain responsif untuk mobile dan desktop
- ✅ Animasi scroll dan hover effects

### 2. **Administrasi (Backend)**
- ✅ Dashboard admin dengan statistik
- ✅ CRUD berita dan program kerja
- ✅ Manajemen user dan hak akses
- ✅ Upload gambar dengan resize otomatis
- ✅ Audit log untuk keamanan

### 3. **Keamanan**
- ✅ Password hashing dengan bcrypt
- ✅ CSRF protection
- ✅ SQL Injection prevention
- ✅ XSS protection
- ✅ Rate limiting pada login
- ✅ Session management
- ✅ File upload validation
- ✅ Input sanitization

### 4. **Database**
- ✅ MySQL dengan relasi yang terstruktur
- ✅ Trigger untuk audit logging
- ✅ Views untuk optimasi query
- ✅ Indexing untuk performa

## 🚀 Instalasi

### Persyaratan Sistem
- Python 3.8+
- MySQL 5.7+
- Redis (optional, untuk rate limiting)

### Langkah Instalasi

1. **Clone repository**
```bash
git clone https://github.com/username/lpm-website.git
cd lpm-website
```

2. **Buat virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup database**
```bash
# Login ke MySQL
mysql -u root -p

# Buat database
CREATE DATABASE lpm_universitas_hkbp;

# Import schema
mysql -u root -p lpm_universitas_hkbp < database_schema.sql
```

5. **Konfigurasi environment**
```bash
# Copy file .env.example ke .env
cp .env.example .env

# Edit file .env dengan konfigurasi Anda
```

6. **Jalankan aplikasi**
```bash
python run.py
```

Aplikasi akan berjalan di `http://localhost:5000`

## 📁 Struktur Folder