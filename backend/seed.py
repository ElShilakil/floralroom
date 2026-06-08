from app import app
from models import db, User
import os

def seed():
    with app.app_context():
        # Usar rutas absolutas o relativas al archivo actual para asegurar que se borra
        db_path = os.path.join(os.path.dirname(__file__), 'floralroom.db')
        if os.path.exists(db_path):
            os.remove(db_path)
            print(f"Base de datos eliminada: {db_path}")
        
        # Eliminar todas las tablas por si la base de datos no se borró
        db.drop_all()
        db.create_all()
        
        # Default Users
        users = [
            {'username': 'kymberly.floral', 'role': 'admin', 'password': 'FloralAdmin123!', 'initials': 'KF'},
            {'username': 'ruby.floral', 'role': 'employee', 'password': 'FloralUser123!', 'initials': 'RF'},
            {'username': 'ilse.floral', 'role': 'employee', 'password': 'FloralUser123!', 'initials': 'IF'}
        ]

        for u_data in users:
            user = User(username=u_data['username'], role=u_data['role'], initials=u_data['initials'])
            user.set_password(u_data['password'])
            # PIN starts as NULL, will be configured on first device login
            db.session.add(user)
        
        db.session.commit()
        print("Base de datos reiniciada con usuarios kymberly.floral, ruby.floral e ilse.floral.")

if __name__ == '__main__':
    seed()
