#!/usr/bin/env python3
"""
LPM Universitas HKBP Nommensen Pematangsiantar
Website Lembaga Penjaminan Mutu
"""

import os
from app import create_app, db
from app.models import User, Berita, Program
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create Flask app
app = create_app()

# Shell context
@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'User': User,
        'Berita': Berita,
        'Program': Program
    }

if __name__ == '__main__':
    # Create tables if not exist
    with app.app_context():
        db.create_all()
        
        # Create admin user if not exist
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            from werkzeug.security import generate_password_hash
            admin = User(
                username='admin',
                email='admin@lpm.university.ac.id',
                password_hash=generate_password_hash('admin123'),
                role='admin',
                nama_lengkap='Administrator LPM'
            )
            db.session.add(admin)
            db.session.commit()
            print('Admin user created successfully!')
            print('Username: admin')
            print('Password: admin123')
            print('Please change the default password after first login!')
    
    # Run the application
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    )