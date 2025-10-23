"""
LPM Universitas HKBP Nommensen Pematangsiantar
Database Models
"""

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False, index=True)
    email = db.Column(db.String(100), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum('admin', 'user'), default='user', nullable=False)
    nama_lengkap = db.Column(db.String(100), nullable=False)
    nomor_telepon = db.Column(db.String(20))
    foto_profil = db.Column(db.String(255))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    berita = db.relationship('Berita', backref='penulis', lazy='dynamic')
    programs = db.relationship('Program', backref='penanggung_jawab', lazy='dynamic')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        return self.role == 'admin'
    
    def __repr__(self):
        return f'<User {self.username}>'

class Berita(db.Model):
    __tablename__ = 'berita'
    
    id = db.Column(db.Integer, primary_key=True)
    judul = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), unique=True, nullable=False, index=True)
    isi = db.Column(db.Text, nullable=False)
    ringkasan = db.Column(db.Text)
    gambar = db.Column(db.String(255))
    status = db.Column(db.Enum('draft', 'published'), default='draft', nullable=False)
    tanggal_publish = db.Column(db.DateTime)
    penulis_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Berita {self.judul}>'

class Program(db.Model):
    __tablename__ = 'programs'
    
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(255), nullable=False)
    deskripsi = db.Column(db.Text, nullable=False)
    tujuan = db.Column(db.Text)
    gambar = db.Column(db.String(255))
    status = db.Column(db.Enum('draft', 'published'), default='draft', nullable=False)
    tanggal_mulai = db.Column(db.Date)
    tanggal_selesai = db.Column(db.Date)
    penanggung_jawab_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Program {self.nama}>'

class Kontak(db.Model):
    __tablename__ = 'kontak'
    
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    nomor_telepon = db.Column(db.String(20))
    subjek = db.Column(db.String(255), nullable=False)
    pesan = db.Column(db.Text, nullable=False)
    status = db.Column(db.Enum('new', 'read', 'replied'), default='new', nullable=False)
    tanggal = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Kontak {self.nama}>'

class ProfilLPM(db.Model):
    __tablename__ = 'profil_lpm'
    
    id = db.Column(db.Integer, primary_key=True)
    visi = db.Column(db.Text, nullable=False)
    misi = db.Column(db.Text, nullable=False)
    tujuan = db.Column(db.Text, nullable=False)
    struktur_organisasi = db.Column(db.Text)
    alamat = db.Column(db.Text)
    nomor_telepon = db.Column(db.String(20))
    email = db.Column(db.String(100))
    website = db.Column(db.String(255))
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<ProfilLPM {self.id}>'