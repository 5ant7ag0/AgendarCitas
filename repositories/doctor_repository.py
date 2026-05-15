#repositories/doctor_repository.py
from models import db, Doctor

class DoctorRepository:
    """
    Repositorio para la entidad Doctor.
    Maneja la persistencia y consultas de doctores.
    """
    
    @staticmethod
    def get_all():
        """Obtiene todos los doctores registrados."""
        return Doctor.query.all()

    @staticmethod
    def create(nombre, especialidad):
        """Crea y persiste un nuevo doctor."""
        nuevo = Doctor(nombre=nombre, especialidad=especialidad)
        db.session.add(nuevo)
        db.session.commit()
        return nuevo
