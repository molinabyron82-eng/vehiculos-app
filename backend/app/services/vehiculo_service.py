from app import db
from app.models.vehiculo import Vehiculo
from sqlalchemy.exc import IntegrityError
from sqlalchemy import or_

class VehiculoService:
    """
    Servicio para operaciones de Vehículos
    Aquí va la lógica de negocio
    """
    
    @staticmethod
    def crear_vehiculo(data):
        """Crear nuevo vehículo"""
        try:
            vehiculo = Vehiculo(
                placa=data['placa'].upper(),
                marca=data['marca'],
                modelo=data['modelo'],
                color=data['color'],
                estado=data.get('estado', 'Activo')
            )
            db.session.add(vehiculo)
            db.session.commit()
            return vehiculo, None
        except IntegrityError:
            db.session.rollback()
            return None, {'placa': 'La placa ya existe'}
        except Exception as e:
            db.session.rollback()
            return None, {'error': str(e)}
    
    @staticmethod
    def obtener_todos():
        """Obtener todos los vehículos"""
        return Vehiculo.query.all()
    
    @staticmethod
    def obtener_por_id(id):
        """Obtener vehículo por ID"""
        return Vehiculo.query.get(id)
    
    @staticmethod
    def actualizar_vehiculo(id, data):
        """Actualizar vehículo existente"""
        try:
            vehiculo = Vehiculo.query.get(id)
            if not vehiculo:
                return None, {'error': 'Vehículo no encontrado'}
            
            vehiculo.placa = data.get('placa', vehiculo.placa).upper()
            vehiculo.marca = data.get('marca', vehiculo.marca)
            vehiculo.modelo = data.get('modelo', vehiculo.modelo)
            vehiculo.color = data.get('color', vehiculo.color)
            vehiculo.estado = data.get('estado', vehiculo.estado)
            
            db.session.commit()
            return vehiculo, None
        except IntegrityError:
            db.session.rollback()
            return None, {'placa': 'La placa ya existe'}
        except Exception as e:
            db.session.rollback()
            return None, {'error': str(e)}
    
    @staticmethod
    def eliminar_vehiculo(id):
        """Eliminar vehículo"""
        try:
            vehiculo = Vehiculo.query.get(id)
            if not vehiculo:
                return False, {'error': 'Vehículo no encontrado'}
            
            db.session.delete(vehiculo)
            db.session.commit()
            return True, None
        except Exception as e:
            db.session.rollback()
            return False, {'error': str(e)}

    @staticmethod
    def buscar_vehiculos(filtros):
        """Buscar y/o filtrar vehículos"""
        query = Vehiculo.query

        # Filtro por término de búsqueda general (placa, marca, modelo)
        if 'termino' in filtros and filtros['termino']:
            termino_busqueda = f"%{filtros['termino']}%"
            query = query.filter(
                or_(
                    Vehiculo.placa.ilike(termino_busqueda),
                    Vehiculo.marca.ilike(termino_busqueda),
                    Vehiculo.modelo.ilike(termino_busqueda)
                )
            )
        
        # Filtro por estado
        if 'estado' in filtros and filtros['estado']:
            query = query.filter(Vehiculo.estado == filtros['estado'])
            
        return query.all()
