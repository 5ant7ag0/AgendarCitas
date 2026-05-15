#repositories/cita_repository.py
from models import db, Cita

class CitaRepository:
    """
    Repositorio para la entidad Cita.
    Maneja la lógica de almacenamiento de citas médicas.
    """
    
    @staticmethod
    def get_all():
        """Obtiene todas las citas agendadas."""
        return Cita.query.all()

    @staticmethod
    def create(fecha, paciente_id, doctor_id):
        """Crea y persiste una nueva cita."""
        nueva_cita = Cita(
            fecha_hora=fecha,
            paciente_id=paciente_id,
            doctor_id=doctor_id
        )
        db.session.add(nueva_cita)
        db.session.commit()
        return nueva_cita
