from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import bcrypt

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    role = db.Column(db.String(20), nullable=False) # 'admin' or 'employee'
    password_hash = db.Column(db.Text, nullable=False)
    pin_hash = db.Column(db.Text, nullable=True) # BCrypt hash for NIP
    initials = db.Column(db.String(5))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def set_pin(self, pin):
        # We use bcrypt directly for PIN since it's 6 digits
        salt = bcrypt.gensalt()
        self.pin_hash = bcrypt.hashpw(pin.encode('utf-8'), salt).decode('utf-8')

    def check_pin(self, pin):
        if not self.pin_hash:
            return False
        return bcrypt.checkpw(pin.encode('utf-8'), self.pin_hash.encode('utf-8'))

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'role': self.role,
            'initials': self.initials
        }
