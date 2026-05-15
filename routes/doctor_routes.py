#routes/doctor_routes.py
from flask import Blueprint, request, jsonify
from services.doctor_service import DoctorService

doctor_bp = Blueprint('doctor', __name__)

@doctor_bp.route('/doctores', methods=['GET'])
def get_doctores():
    """Endpoint para listar doctores."""
    try:
        return jsonify(DoctorService.listar_doctores()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@doctor_bp.route('/doctores', methods=['POST'])
def post_doctor():
    """Endpoint para crear un doctor."""
    try:
        data = request.get_json()
        resultado = DoctorService.crear_doctor(data)
        return jsonify(resultado), 201
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500
