from app import db
from datetime import datetime, timezone

class Vehiculo(db.Model):
    """
    Modelo de Vehículo
    """
    __tablename__ = 'vehiculos'
    
    id = db.Column(db.Integer, primary_key=True)
    placa = db.Column(db.String(10), unique=True, nullable=False, index=True)
    marca = db.Column(db.String(50), nullable=False)
    modelo = db.Column(db.String(50), nullable=False)
    color = db.Column(db.String(30), nullable=False)
    estado = db.Column(db.String(20), default='Activo', nullable=False)
    fechaCreacion = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    
    def to_dict(self):
        """Convertir modelo a diccionario"""
        return {
            'id': self.id,
            'placa': self.placa,
            'marca': self.marca,
            'modelo': self.modelo,
            'color': self.color,
            'estado': self.estado,
            'fechaCreacion': self.fechaCreacion.isoformat()
        }
    
    def __repr__(self):
        return f'<Vehiculo {self.placa}>'
