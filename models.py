#models.py
from flask_sqlalchemy import SQLAlchemy

# Inicialización de la extensión SQLAlchemy. 
# Se define aquí para ser importada por los modelos y las rutas.
db = SQLAlchemy()

class Paciente(db.Model):
    """
    Representa a un paciente en el sistema.
    """
    __tablename__ = 'Pacientes'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    apellido = db.Column(db.String(100), nullable=False)
    
    # Relación: Un paciente puede tener muchas citas (uno a muchos)
    citas = db.relationship('Cita', backref='paciente', lazy=True)

    def to_dict(self):
        """Convierte el objeto a un diccionario para respuestas JSON."""
        return {"id": self.id, "nombre": self.nombre, "apellido": self.apellido}

class Doctor(db.Model):
    """
    Representa a un médico en el sistema con su especialidad.
    """
    __tablename__ = 'Doctores'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    especialidad = db.Column(db.String(100), nullable=False)
    
    # Relación: Un doctor puede tener muchas citas asignadas (uno a muchos)
    citas = db.relationship('Cita', backref='doctor', lazy=True)

    def to_dict(self):
        """Convierte el objeto a un diccionario para respuestas JSON."""
        return {"id": self.id, "nombre": self.nombre, "especialidad": self.especialidad}

class Cita(db.Model):
    """
    Representa una cita médica, relacionando a un paciente con un doctor.
    """
    __tablename__ = 'Citas'
    id = db.Column(db.Integer, primary_key=True)
    fecha_hora = db.Column(db.String(50), nullable=False)
    
    # Claves foráneas (Relaciones de base de datos)
    paciente_id = db.Column(db.Integer, db.ForeignKey('Pacientes.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('Doctores.id'), nullable=False)

    def to_dict(self):
        """Convierte el objeto a un diccionario incluyendo datos de relaciones."""
        return {
            "id": self.id,
            "fecha": self.fecha_hora,
            "paciente": self.paciente.nombre,
            "doctor": self.doctor.nombre
        }
