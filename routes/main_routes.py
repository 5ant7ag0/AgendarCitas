#routes/main_routes.py
from flask import Blueprint

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def inicio():
    """Ruta raíz de la API."""
    return {"mensaje": "API de Citas Médicas con Arquitectura Avanzada (Repo/Service)"}
