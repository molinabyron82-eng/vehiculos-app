import os
from datetime import timedelta

class Config:
    """Configuración base"""
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'tu-clave-secreta-muy-segura')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    SWAGGER_TITLE = 'API Gestión de Vehículos'
    SWAGGER_UI_DOC_EXPANSION = 'list'

class DevelopmentConfig(Config):
    """Configuración de desarrollo"""
    DEBUG = True
    # Cadena de conexión para PostgreSQL.
    # Formato: postgresql://<usuario>:<password>@<host>:<puerto>/<nombre_db>
    # Este es el valor por defecto si DATABASE_URL no está en el archivo .env
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'postgresql://postgres:byron@localhost:5432/webVehiculosdb')

class ProductionConfig(Config):
    """Configuración de producción"""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'postgresql://postgres:byron@localhost:5432/webVehiculosdb'
    )
