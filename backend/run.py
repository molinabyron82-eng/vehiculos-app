from app import create_app, db
from app.models import Usuario, Vehiculo
import os
import sys

# Importar la excepción específica de SQLAlchemy
from sqlalchemy.exc import OperationalError
from sqlalchemy import text

app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    with app.app_context():
        try:
            # Intentar una operación simple para verificar la conexión a la BD
            db.session.execute(text('SELECT 1'))
            print("✅ Conexión a la base de datos exitosa.")

            # Crear todas las tablas definidas en los modelos si no existen
            db.create_all()
            print("🔧 Tablas de la base de datos verificadas/creadas.")

            # Crear usuarios de prueba si no existen
            if not Usuario.query.filter_by(email='admin@example.com').first():
                admin = Usuario(nombre='Administrador', email='admin@example.com', rol='ADMIN')
                admin.set_password('admin123')
                db.session.add(admin)
                
                usuario = Usuario(nombre='Usuario Común', email='usuario@example.com', rol='USUARIO')
                usuario.set_password('usuario123')
                db.session.add(usuario)
                
                db.session.commit()
                print("👥 Usuarios de prueba creados.")

        except OperationalError as e:
            print("\n" + "="*60)
            print("❌ ERROR: NO SE PUDO CONECTAR A LA BASE DE DATOS POSTGRESQL")
            print("="*60)
            print("Verifica lo siguiente:")
            print("  1. ¿El servicio de PostgreSQL está corriendo en tu máquina?")
            print("  2. ¿El archivo 'backend/.env' existe?")
            print("  3. ¿La variable 'DATABASE_URL' en '.env' tiene el usuario y la contraseña correctos?")
            print("\nDetalle del error original:", e)
            print("="*60 + "\n")
            sys.exit(1) # Detener la ejecución si la BD no está disponible
    
    app.run(debug=True, host='0.0.0.0', port=5000)
