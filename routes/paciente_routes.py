#routes/paciente_routes.py
from flask import Blueprint, request, jsonify
from services.paciente_service import PacienteService

paciente_bp = Blueprint('paciente', __name__)

@paciente_bp.route('/pacientes', methods=['GET'])
def get_pacientes():
    """Endpoint para listar pacientes."""
    try:
        return jsonify(PacienteService.listar_pacientes()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@paciente_bp.route('/pacientes', methods=['POST'])
def post_paciente():
    """Endpoint para crear un paciente."""
    try:
        data = request.get_json()
        resultado = PacienteService.crear_paciente(data)
        return jsonify(resultado), 201
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500
