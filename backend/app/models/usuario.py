from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class Usuario(db.Model):
    """
    Modelo de Usuario
    """
    __tablename__ = 'usuarios'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.String(20), default='USUARIO', nullable=False)  # ADMIN o USUARIO
    
    def set_password(self, password):
        """Encriptar contraseña"""
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        """Verificar contraseña"""
        return check_password_hash(self.password, password)
    
    def to_dict(self):
        """Convertir modelo a diccionario"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'email': self.email,
            'rol': self.rol
        }
    
    def __repr__(self):
        return f'<Usuario {self.email}>'
