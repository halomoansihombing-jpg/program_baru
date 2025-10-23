"""
LPM Universitas HKBP Nommensen Pematangsiantar
Security Functions
"""

import os
import re
import secrets
from PIL import Image
from flask import current_app
from werkzeug.utils import secure_filename

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

def secure_filename_custom(filename):
    """Generate secure filename with timestamp"""
    import uuid
    from datetime import datetime
    
    # Get file extension
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
    
    # Generate unique filename
    unique_filename = f"{uuid.uuid4().hex}_{int(datetime.now().timestamp())}.{ext}"
    
    return unique_filename

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number format"""
    # Remove all non-numeric characters
    phone_clean = re.sub(r'\D', '', phone)
    
    # Check if phone number is valid (10-15 digits)
    return 10 <= len(phone_clean) <= 15

def sanitize_input(text):
    """Sanitize user input to prevent XSS"""
    if not text:
        return text
    
    # Remove potentially dangerous characters
    dangerous_chars = ['<', '>', '"', "'", '&', '%', '$', '#', '@', '!']
    
    for char in dangerous_chars:
        text = text.replace(char, '')
    
    return text.strip()

def resize_image(image_path, output_size=(800, 600)):
    """Resize image to specified size"""
    try:
        with Image.open(image_path) as img:
            # Convert to RGB if necessary
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Resize image
            img.thumbnail(output_size, Image.Resampling.LANCZOS)
            
            # Save resized image
            img.save(image_path, 'JPEG', quality=85)
            
            return True
    except Exception as e:
        current_app.logger.error(f"Error resizing image: {str(e)}")
        return False

def generate_csrf_token():
    """Generate CSRF token"""
    return secrets.token_urlsafe(32)

def validate_password_strength(password):
    """Validate password strength"""
    if len(password) < 8:
        return False, "Password minimal 8 karakter"
    
    if not re.search(r"[A-Z]", password):
        return False, "Password harus mengandung huruf besar"
    
    if not re.search(r"[a-z]", password):
        return False, "Password harus mengandung huruf kecil"
    
    if not re.search(r"\d", password):
        return False, "Password harus mengandung angka"
    
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password harus mengandung karakter spesial"
    
    return True, "Password kuat"

def clean_html(html):
    """Clean HTML content to prevent XSS"""
    import bleach
    
    allowed_tags = ['p', 'br', 'strong', 'em', 'u', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 
                   'ul', 'ol', 'li', 'blockquote', 'a', 'img']
    
    allowed_attributes = {
        'a': ['href', 'title'],
        'img': ['src', 'alt', 'width', 'height']
    }
    
    return bleach.clean(html, tags=allowed_tags, attributes=allowed_attributes)