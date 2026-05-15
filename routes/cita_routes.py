#routes/cita_routes.py
from flask import Blueprint, request, jsonify
from services.cita_service import CitaService

cita_bp = Blueprint('cita', __name__)

@cita_bp.route('/citas', methods=['GET'])
def get_citas():
    """Endpoint para listar todas las citas."""
    try:
        return jsonify(CitaService.listar_citas()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@cita_bp.route('/citas', methods=['POST'])
def post_cita():
    """Endpoint para agendar una cita."""
    try:
        data = request.get_json()
        resultado = CitaService.agendar_cita(data)
        return jsonify(resultado), 201
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500
