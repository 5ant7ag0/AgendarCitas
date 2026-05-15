#repositories/paciente_repository.py
from models import db, Paciente

class PacienteRepository:
    """
    Repositorio para la entidad Paciente.
    Maneja todas las consultas directas a la base de datos.
    """
    
    @staticmethod
    def get_all():
        """Obtiene todos los pacientes de la base de datos."""
        return Paciente.query.all()

    @staticmethod
    def create(nombre, apellido):
        """Crea y persiste un nuevo paciente."""
        nuevo = Paciente(nombre=nombre, apellido=apellido)
        db.session.add(nuevo)
        db.session.commit()
        return nuevo
