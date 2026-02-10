from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flasgger import Swagger
from flask_cors import CORS
from .config.config import DevelopmentConfig, ProductionConfig

# Inicialización de extensiones
db = SQLAlchemy()
jwt = JWTManager()

def create_app(config_name='development'):
    """Crea y configura una instancia de la aplicación Flask."""
    app = Flask(__name__)

    # Cargar configuración basada en el nombre del entorno
    if config_name == 'production':
        app.config.from_object(ProductionConfig)
    else:
        app.config.from_object(DevelopmentConfig)

    # Habilitar CORS para toda la aplicación, permitiendo solicitudes
    # desde cualquier origen. Para producción, es mejor restringirlo.
    CORS(app)

    # Inicializar extensiones con la app
    db.init_app(app)
    jwt.init_app(app)
    Swagger(app)

    # Registrar los Blueprints (rutas)
    from .routes.auth import auth_bp
    from .routes.vehiculos import vehiculos_bp
    from .routes.health import health_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(vehiculos_bp, url_prefix='/api/vehiculos')
    app.register_blueprint(health_bp, url_prefix='/')

    return app