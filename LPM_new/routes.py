"""
LPM Universitas HKBP Nommensen Pematangsiantar
Main Routes
"""

from flask import render_template, request, flash, redirect, url_for, jsonify
from app.main import bp
from app import db
from app.models import Berita, Program, ProfilLPM, Kontak
from app.security import sanitize_input, validate_email
from datetime import datetime

@bp.route('/')
@bp.route('/index')
def index():
    """Landing page LPM"""
    # Get latest news
    latest_news = Berita.query.filter_by(status='published')\
        .order_by(Berita.tanggal_publish.desc())\
        .limit(3).all()
    
    # Get active programs
    active_programs = Program.query.filter_by(status='published')\
        .order_by(Program.created_at.desc())\
        .limit(4).all()
    
    # Get LPM profile
    profil = ProfilLPM.query.first()
    
    return render_template('index.html',
                         title='LPM Universitas HKBP Nommensen Pematangsiantar',
                         latest_news=latest_news,
                         active_programs=active_programs,
                         profil=profil)

@bp.route('/profil')
def profil():
    """Profil LPM page"""
    profil = ProfilLPM.query.first()
    return render_template('profil.html',
                         title='Profil LPM - Universitas HKBP Nommensen',
                         profil=profil)

@bp.route('/berita')
def berita():
    """Berita LPM page"""
    page = request.args.get('page', 1, type=int)
    news = Berita.query.filter_by(status='published')\
        .order_by(Berita.tanggal_publish.desc())\
        .paginate(page=page, per_page=6, error_out=False)
    
    return render_template('berita.html',
                         title='Berita LPM - Universitas HKBP Nommensen',
                         news=news)

@bp.route('/berita/<slug>')
def berita_detail(slug):
    """Detail berita page"""
    berita = Berita.query.filter_by(slug=slug, status='published').first_or_404()
    
    # Get related news
    related_news = Berita.query.filter(
        Berita.id != berita.id,
        Berita.status == 'published'
    ).order_by(Berita.tanggal_publish.desc()).limit(3).all()
    
    return render_template('berita_detail.html',
                         title=berita.judul,
                         berita=berita,
                         related_news=related_news)

@bp.route('/program')
def program():
    """Program LPM page"""
    page = request.args.get('page', 1, type=int)
    programs = Program.query.filter_by(status='published')\
        .order_by(Program.created_at.desc())\
        .paginate(page=page, per_page=6, error_out=False)
    
    return render_template('program.html',
                         title='Program LPM - Universitas HKBP Nommensen',
                         programs=programs)

@bp.route('/program/<int:id>')
def program_detail(id):
    """Detail program page"""
    program = Program.query.filter_by(id=id, status='published').first_or_404()
    return render_template('program_detail.html',
                         title=program.nama,
                         program=program)

@bp.route('/kontak', methods=['GET', 'POST'])
def kontak():
    """Kontak LPM page"""
    if request.method == 'POST':
        nama = sanitize_input(request.form.get('nama'))
        email = sanitize_input(request.form.get('email'))
        nomor_telepon = sanitize_input(request.form.get('nomor_telepon'))
        subjek = sanitize_input(request.form.get('subjek'))
        pesan = sanitize_input(request.form.get('pesan'))
        
        # Validation
        errors = []
        if not nama or len(nama) < 3:
            errors.append('Nama minimal 3 karakter')
        if not email or not validate_email(email):
            errors.append('Email tidak valid')
        if not subjek or len(subjek) < 5:
            errors.append('Subjek minimal 5 karakter')
        if not pesan or len(pesan) < 10:
            errors.append('Pesan minimal 10 karakter')
        
        if errors:
            for error in errors:
                flash(error, 'danger')
            return redirect(url_for('main.kontak'))
        
        # Save to database
        try:
            kontak_baru = Kontak(
                nama=nama,
                email=email,
                nomor_telepon=nomor_telepon,
                subjek=subjek,
                pesan=pesan
            )
            db.session.add(kontak_baru)
            db.session.commit()
            
            flash('Pesan Anda telah terkirim. Kami akan segera merespons.', 'success')
            return redirect(url_for('main.kontak'))
        except Exception as e:
            db.session.rollback()
            flash('Terjadi kesalahan saat mengirim pesan. Silakan coba lagi.', 'danger')
            return redirect(url_for('main.kontak'))
    
    return render_template('kontak.html',
                         title='Kontak LPM - Universitas HKBP Nommensen')

@bp.route('/api/news/latest')
def api_latest_news():
    """API untuk latest news (untuk AJAX)"""
    latest_news = Berita.query.filter_by(status='published')\
        .order_by(Berita.tanggal_publish.desc())\
        .limit(5).all()
    
    news_data = []
    for news in latest_news:
        news_data.append({
            'id': news.id,
            'judul': news.judul,
            'slug': news.slug,
            'ringkasan': news.ringkasan,
            'gambar': news.gambar,
            'tanggal_publish': news.tanggal_publish.isoformat() if news.tanggal_publish else None
        })
    
    return jsonify(news_data)

@bp.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@bp.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500