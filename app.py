#app.py
import os
from flask import Flask
from dotenv import load_dotenv
from models import db

# Importación de Blueprints desde la nueva carpeta routes
from routes.main_routes import main_bp
from routes.paciente_routes import paciente_bp
from routes.doctor_routes import doctor_bp
from routes.cita_routes import cita_bp

# 1. CARGA DE CONFIGURACIÓN
load_dotenv()

def create_app():
    """
    Factoría de la aplicación Flask.
    Configura la base de datos y registra los Blueprints de cada entidad.
    """
    app = Flask(__name__)

    # Configuración de SQL Server
    server = os.getenv('DB_SERVER')
    database = os.getenv('DB_NAME')
    username = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')
    
    connection_string = (
        f"mssql+pyodbc://{username}:{password}@{server}/{database}?"
        "driver=ODBC+Driver+18+for+SQL+Server&"
        "Encrypt=no&"
        "TrustServerCertificate=yes&"
        "Connection+Timeout=30"
    )

    app.config['SQLALCHEMY_DATABASE_URI'] = connection_string
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # 2. INICIALIZACIÓN DE EXTENSIONES
    db.init_app(app)

    # 3. REGISTRO DE BLUEPRINTS (Rutas organizadas por carpetas)
    app.register_blueprint(main_bp)
    app.register_blueprint(paciente_bp)
    app.register_blueprint(doctor_bp)
    app.register_blueprint(cita_bp)

    # 4. CREACIÓN DE TABLAS
    with app.app_context():
        db.create_all()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)