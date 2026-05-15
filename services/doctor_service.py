#services/doctor_service.py
from repositories.doctor_repository import DoctorRepository

class DoctorService:
    """
    Capa de servicios para Doctores.
    Gestiona la lógica relacionada con el personal médico.
    """
    
    @staticmethod
    def listar_doctores():
        """Retorna todos los doctores en formato diccionario."""
        doctores = DoctorRepository.get_all()
        return [d.to_dict() for d in doctores]

    @staticmethod
    def crear_doctor(datos):
        """Valida datos y registra un nuevo doctor."""
        if not datos.get('nombre') or not datos.get('especialidad'):
            raise ValueError("Nombre y especialidad son obligatorios")
            
        nuevo = DoctorRepository.create(datos['nombre'], datos['especialidad'])
        return {"mensaje": "Doctor creado", "id": nuevo.id}
