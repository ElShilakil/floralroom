import os
import time
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_migrate import Migrate
from models import db, User
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
# Configuración obligatoria de PostgreSQL. Debe estar definida en el archivo .env
database_url = os.getenv('DATABASE_URL')
if not database_url:
    raise ValueError("No se encontró la variable de entorno DATABASE_URL. Verifica tu archivo .env")

app.config['SQLALCHEMY_DATABASE_URI'] = database_url
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)
CORS(app)

# Flask-Limiter: 5 intentos cada 15 minutos
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour"],
    storage_uri="memory://",
)

@app.after_request
def security_delay(response):
    # Si la respuesta es error de autenticación o demasiadas peticiones, retrasamos 1 segundo
    if response.status_code in [401, 429]:
        time.sleep(1)
    return response

@app.route('/api/login/master', methods=['POST'])
@limiter.limit("5 per 15 minutes")
def master_login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    user = User.query.filter_by(username=username).first()
    
    if user and user.check_password(password):
        user_data = user.to_dict()
        user_data['needs_pin'] = user.pin_hash is None # Indica si debe configurar NIP
        return jsonify(user_data), 200
    
    return jsonify({"error": "Credenciales inválidas"}), 401

@app.route('/api/user/set-pin', methods=['POST'])
@limiter.limit("5 per 15 minutes")
def set_pin():
    data = request.json
    user_id = data.get('user_id')
    pin = data.get('pin')
    
    user = User.query.get(user_id)
    if user:
        user.set_pin(pin)
        db.session.commit()
        return jsonify({"message": "NIP configurado correctamente"}), 200
    
    return jsonify({"error": "Usuario no encontrado"}), 404

@app.route('/api/login/pin', methods=['POST'])
@limiter.limit("5 per 15 minutes")
def pin_login():
    data = request.json
    user_id = data.get('user_id')
    pin = data.get('pin')
    
    user = User.query.get(user_id)
    
    if user and user.role == 'employee' and user.check_pin(pin):
        return jsonify({"message": "Login exitoso", "user": user.to_dict()}), 200
    
    return jsonify({"error": "NIP incorrecto"}), 401

@app.route('/api/login/admin', methods=['POST'])
@limiter.limit("5 per 15 minutes")
def admin_login():
    data = request.json
    user_id = data.get('user_id')
    password = data.get('password')
    
    user = User.query.get(user_id)
    
    if user and user.role == 'admin' and user.check_password(password):
        # Aquí se podrían añadir validaciones extras de complejidad si no se hicieron en el set_password
        return jsonify({"message": "Login exitoso", "user": user.to_dict()}), 200
    
    return jsonify({"error": "Contraseña incorrecta"}), 401

if __name__ == '__main__':
    # Nota: Las tablas ahora se gestionan mediante Flask-Migrate
    # flask db init, flask db migrate, flask db upgrade
    app.run(debug=True, port=5000)
