-- LPM Universitas HKBP Nommensen Pematangsiantar
-- Database Schema

-- Create database
CREATE DATABASE IF NOT EXISTS lpm_universitas_hkbp;
USE lpm_universitas_hkbp;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'user') DEFAULT 'user' NOT NULL,
    nama_lengkap VARCHAR(100) NOT NULL,
    nomor_telepon VARCHAR(20),
    foto_profil VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_role (role)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Berita table
CREATE TABLE IF NOT EXISTS berita (
    id INT AUTO_INCREMENT PRIMARY KEY,
    judul VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    isi TEXT NOT NULL,
    ringkasan TEXT,
    gambar VARCHAR(255),
    status ENUM('draft', 'published') DEFAULT 'draft' NOT NULL,
    tanggal_publish TIMESTAMP NULL,
    penulis_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_slug (slug),
    INDEX idx_status (status),
    INDEX idx_tanggal_publish (tanggal_publish),
    INDEX idx_penulis (penulis_id),
    FOREIGN KEY (penulis_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Program table
CREATE TABLE IF NOT EXISTS programs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(255) NOT NULL,
    deskripsi TEXT NOT NULL,
    tujuan TEXT,
    gambar VARCHAR(255),
    status ENUM('draft', 'published') DEFAULT 'draft' NOT NULL,
    tanggal_mulai DATE,
    tanggal_selesai DATE,
    penanggung_jawab_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_status (status),
    INDEX idx_tanggal_mulai (tanggal_mulai),
    INDEX idx_penanggung_jawab (penanggung_jawab_id),
    FOREIGN KEY (penanggung_jawab_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Kontak table
CREATE TABLE IF NOT EXISTS kontak (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    nomor_telepon VARCHAR(20),
    subjek VARCHAR(255) NOT NULL,
    pesan TEXT NOT NULL,
    status ENUM('new', 'read', 'replied') DEFAULT 'new' NOT NULL,
    tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_status (status),
    INDEX idx_tanggal (tanggal),
    INDEX idx_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Profil LPM table
CREATE TABLE IF NOT EXISTS profil_lpm (
    id INT AUTO_INCREMENT PRIMARY KEY,
    visi TEXT NOT NULL,
    misi TEXT NOT NULL,
    tujuan TEXT NOT NULL,
    struktur_organisasi TEXT,
    alamat TEXT,
    nomor_telepon VARCHAR(20),
    email VARCHAR(100),
    website VARCHAR(255),
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Audit Log table for security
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
    INDEX idx_created_at (created_at),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Login attempts table for security
CREATE TABLE IF NOT EXISTS login_attempts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    ip_address VARCHAR(45) NOT NULL,
    success BOOLEAN DEFAULT FALSE,
    attempted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_username (username),
    INDEX idx_ip_address (ip_address),
    INDEX idx_attempted_at (attempted_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Session table
CREATE TABLE IF NOT EXISTS sessions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    session_token VARCHAR(255) UNIQUE NOT NULL,
    ip_address VARCHAR(45),
    user_agent TEXT,
    expires_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_session_token (session_token),
    INDEX idx_user_id (user_id),
    INDEX idx_expires_at (expires_at),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert default admin user (password: admin123)
INSERT INTO users (username, email, password_hash, role, nama_lengkap, nomor_telepon, is_active) 
VALUES (
    'admin', 
    'admin@lpm.university.ac.id', 
    'pbkdf2:sha256:260000$kH6VJiCmRzQoWdOa$8c7ac9e2e46e9a8b94f6d8a7c5e1f6b4a3d2c1e0f9g8h7i6j5k4l3m2n1o0p', 
    'admin', 
    'Administrator LPM', 
    '0622-23456', 
    TRUE
);

-- Insert default LPM profile
INSERT INTO profil_lpm (visi, misi, tujuan, alamat, nomor_telepon, email, website) VALUES (
    'Menjadi lembaga penjaminan mutu yang unggul dalam mendukung tercapainya universitas berkualitas.',
    
    '1. Menyusun dan mengembangkan sistem penjaminan mutu internal.\\n2. Melakukan audit mutu internal secara berkala.\\n3. Membantu unit-unit dalam peningkatan mutu.\\n4. Menyediakan data dan informasi mutu.\\n5. Menjalin kerjasama dengan lembaga eksternal.',
    
    '1. Meningkatkan kualitas pendidikan tinggi.\\n2. Menciptakan sistem penjaminan mutu yang efektif.\\n3. Memastikan kepatuhan terhadap standar mutu.\\n4. Mendorong budaya mutu di seluruh universitas.',
    
    'Jl. Sutomo No. 4A, Pematangsiantar, Sumatera Utara',
    '(0622) 23456',
    'lpm@ukbpnommensen.ac.id',
    'https://ukbpnommensen.ac.id/lpm'
);

-- Create triggers for audit logging
DELIMITER //

CREATE TRIGGER after_users_update
AFTER UPDATE ON users
FOR EACH ROW
BEGIN
    INSERT INTO audit_log (user_id, action, table_name, record_id, new_values, old_values)
    VALUES (NEW.id, 'UPDATE', 'users', NEW.id, 
            JSON_OBJECT('username', NEW.username, 'email', NEW.email, 'role', NEW.role),
            JSON_OBJECT('username', OLD.username, 'email', OLD.email, 'role', OLD.role));
END//

CREATE TRIGGER after_berita_insert
AFTER INSERT ON berita
FOR EACH ROW
BEGIN
    INSERT INTO audit_log (user_id, action, table_name, record_id, new_values)
    VALUES (NEW.penulis_id, 'INSERT', 'berita', NEW.id, 
            JSON_OBJECT('judul', NEW.judul, 'status', NEW.status));
END//

CREATE TRIGGER after_berita_update
AFTER UPDATE ON berita
FOR EACH ROW
BEGIN
    INSERT INTO audit_log (user_id, action, table_name, record_id, new_values, old_values)
    VALUES (NEW.penulis_id, 'UPDATE', 'berita', NEW.id, 
            JSON_OBJECT('judul', NEW.judul, 'status', NEW.status),
            JSON_OBJECT('judul', OLD.judul, 'status', OLD.status));
END//

CREATE TRIGGER after_programs_insert
AFTER INSERT ON programs
FOR EACH ROW
BEGIN
    INSERT INTO audit_log (user_id, action, table_name, record_id, new_values)
    VALUES (NEW.penanggung_jawab_id, 'INSERT', 'programs', NEW.id, 
            JSON_OBJECT('nama', NEW.nama, 'status', NEW.status));
END//

DELIMITER ;

-- Create views for better data access
CREATE VIEW berita_published_view AS
SELECT b.*, u.nama_lengkap as penulis_nama
FROM berita b
JOIN users u ON b.penulis_id = u.id
WHERE b.status = 'published';

CREATE VIEW programs_published_view AS
SELECT p.*, u.nama_lengkap as penanggung_jawab_nama
FROM programs p
LEFT JOIN users u ON p.penanggung_jawab_id = u.id
WHERE p.status = 'published';

-- Create indexes for performance
CREATE INDEX idx_berita_status_tanggal ON berita(status, tanggal_publish);
CREATE INDEX idx_programs_status_tanggal ON programs(status, tanggal_mulai);
CREATE INDEX idx_kontak_status_new ON kontak(status) WHERE status = 'new';

-- Grant privileges (adjust username as needed)
-- GRANT ALL PRIVILEGES ON lpm_universitas_hkbp.* TO 'lpm_user'@'localhost' IDENTIFIED BY 'secure_password_here';
-- FLUSH PRIVILEGES;