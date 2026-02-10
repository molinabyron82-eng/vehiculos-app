"""
Archivo de configuración del __init__ para models
"""

from flask_sqlalchemy import SQLAlchemy

# Esta instancia se inicializa en app/__init__.py
# pero se importa aquí para usarla en los modelos

__all__ = ['db']
