"""
Archivo de ejemplo para migraciones con Alembic
Ejecutar en backend/:
  
  alembic init migrations
  alembic revision --autogenerate -m "crear tablas iniciales"
  alembic upgrade head
"""

# Las migraciones se generan automáticamente desde los modelos
