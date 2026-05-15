#services/paciente_service.py
from repositories.paciente_repository import PacienteRepository

class PacienteService:
    """
    Capa de servicios para Pacientes.
    Contiene la lógica de negocio y validaciones.
    """
    
    @staticmethod
    def listar_pacientes():
        """Obtiene la lista de pacientes procesada."""
        pacientes = PacienteRepository.get_all()
        return [p.to_dict() for p in pacientes]

    @staticmethod
    def crear_paciente(datos):
        """Valida y crea un nuevo paciente."""
        # Aquí se podrían añadir validaciones de negocio
        if not datos.get('nombre') or not datos.get('apellido'):
            raise ValueError("Nombre y apellido son obligatorios")
            
        nuevo = PacienteRepository.create(datos['nombre'], datos['apellido'])
        return {"mensaje": "Paciente creado", "id": nuevo.id}
