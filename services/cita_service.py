#services/cita_service.py
from repositories.cita_repository import CitaRepository

class CitaService:
    """
    Capa de servicios para Citas Médicas.
    Coordina la lógica de agendamiento.
    """
    
    @staticmethod
    def listar_citas():
        """Obtiene el reporte de citas."""
        citas = CitaRepository.get_all()
        return [c.to_dict() for c in citas]

    @staticmethod
    def agendar_cita(datos):
        """Procesa el agendamiento de una nueva cita."""
        if not datos.get('fecha') or not datos.get('paciente_id') or not datos.get('doctor_id'):
            raise ValueError("Fecha, ID de paciente e ID de doctor son obligatorios")
            
        nueva = CitaRepository.create(
            datos['fecha'], 
            datos['paciente_id'], 
            datos['doctor_id']
        )
        return {"mensaje": "Cita agendada", "detalle": nueva.to_dict()}
