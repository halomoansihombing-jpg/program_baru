-- Database Schema for LPM Website
-- LPM Universitas HKBP Nommensen Pematangsiantar

CREATE DATABASE IF NOT EXISTS lpm_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE lpm_db;

-- Users Table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'user') DEFAULT 'user' NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL,
    INDEX idx_username (username),
    INDEX idx_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Profile LPM Table
CREATE TABLE IF NOT EXISTS profil_lpm (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama_lembaga VARCHAR(255) DEFAULT 'LPM Universitas HKBP Nommensen Pematangsiantar',
    visi TEXT,
    misi TEXT,
    alamat TEXT,
    telepon VARCHAR(20),
    email VARCHAR(100),
    website VARCHAR(100),
    logo VARCHAR(255),
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- News Table
CREATE TABLE IF NOT EXISTS berita (
    id INT AUTO_INCREMENT PRIMARY KEY,
    judul VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    isi TEXT NOT NULL,
    gambar VARCHAR(255),
    tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    penulis_id INT NOT NULL,
    is_published BOOLEAN DEFAULT TRUE,
    views INT DEFAULT 0,
    INDEX idx_tanggal (tanggal),
    INDEX idx_slug (slug),
    INDEX idx_published (is_published),
    FOREIGN KEY (penulis_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Programs Table
CREATE TABLE IF NOT EXISTS program (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    deskripsi TEXT,
    gambar VARCHAR(255),
    tanggal_mulai DATE,
    tanggal_selesai DATE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_active (is_active),
    INDEX idx_slug (slug)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Contact Messages Table
CREATE TABLE IF NOT EXISTS kontak (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    telepon VARCHAR(20),
    pesan TEXT NOT NULL,
    tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_read BOOLEAN DEFAULT FALSE,
    INDEX idx_tanggal (tanggal),
    INDEX idx_read (is_read)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Audit Log Table
CREATE TABLE IF NOT EXISTS audit_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    action VARCHAR(100) NOT NULL,
    table_name VARCHAR(50),
    record_id INT,
    old_values JSON,
    new_values JSON,
    ip_address VARCHAR(45),
    user_agent TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_user (user_id),
    INDEX idx_action (action),
    INDEX idx_created (created_at),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert Default Admin User (password: admin123)
INSERT INTO users (username, email, password_hash, role) VALUES 
('admin', 'admin@lpm.com', 'pbkdf2:sha256:260000$kH6VJiCmRzQoWdOa$3c7c2b4a5d6e7f8g9h0i1j2k3l4m5n6o7p8q9r0s1t2u3v4w5x6y7z8a9b0c1d2e3f4', 'admin');

-- Insert Default Profile
INSERT INTO profil_lpm (nama_lembaga, visi, misi, alamat, telepon, email, website) VALUES 
('LPM Universitas HKBP Nommensen Pematangsiantar', 
'Menjadi lembaga penjaminan mutu yang unggul dan terpercaya dalam mendukung peningkatan kualitas pendidikan tinggi.', 
'1. Menyelenggarakan sistem penjaminan mutu yang efektif dan efisien.\n2. Mendorong budaya mutu di seluruh civitas akademika.\n3. Melakukan audit dan evaluasi secara berkala.\n4. Memberikan rekomendasi untuk perbaikan berkelanjutan.', 
'Jl. Sutomo No. 4A Pematangsiantar', 
'(0622) 23456', 
'lpm@uhn.ac.id', 
'https://lpm.uhn.ac.id');

-- Create Indexes for Performance
CREATE INDEX idx_berita_tanggal ON berita(tanggal DESC);
CREATE INDEX idx_berita_published ON berita(is_published, tanggal DESC);
CREATE INDEX idx_program_active ON program(is_active, created_at DESC);