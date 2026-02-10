from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt
from app.models.vehiculo import Vehiculo
from app.services.vehiculo_service import VehiculoService
from app.schemas.vehiculo_schema import VehiculoSchema
from app.utils.decorators import token_requerido, admin_requerido

vehiculos_bp = Blueprint('vehiculos', __name__)

@vehiculos_bp.route('', methods=['POST'])
@token_requerido
def crear_vehiculo():
    """
    Crear nuevo vehículo
    ---
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
        description: JWT token
      - name: body
        in: body
        required: true
        schema:
          properties:
            placa:
              type: string
            marca:
              type: string
            modelo:
              type: string
            color:
              type: string
    responses:
      201:
        description: Vehículo creado exitosamente
      400:
        description: Validación fallida
      409:
        description: Placa duplicada
    """
    data = request.get_json()
    
    # Validar datos
    errores = VehiculoSchema.validar_creacion(data)
    if errores:
        return jsonify({'errores': errores}), 400
    
    # Crear vehículo
    vehiculo, error = VehiculoService.crear_vehiculo(data)
    if error:
        status = 409 if 'placa' in error else 400
        return jsonify({'errores': error}), status
    
    return jsonify({
        'mensaje': 'Vehículo creado exitosamente',
        'vehiculo': vehiculo.to_dict()
    }), 201

@vehiculos_bp.route('', methods=['GET'])
@admin_requerido
def listar_vehiculos():
    """
    Listar todos los vehículos (Solo ADMIN)
    ---
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
        description: JWT token (rol ADMIN requerido)
    responses:
      200:
        description: Lista de vehículos
      403:
        description: No autorizado
    """
    vehiculos = VehiculoService.obtener_todos()
    return jsonify({
        'cantidad': len(vehiculos),
        'vehiculos': [v.to_dict() for v in vehiculos]
    }), 200

@vehiculos_bp.route('/buscar', methods=['GET'])
@token_requerido
def buscar_vehiculos():
    """
    Buscar vehículos por término y/o filtrar por estado.
    ---
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
      - name: termino
        in: query
        type: string
        required: false
        description: Término de búsqueda para placa, marca o modelo.
      - name: estado
        in: query
        type: string
        required: false
        description: Filtrar por estado ('Activo', 'Inactivo').
    responses:
      200:
        description: Lista de vehículos que coinciden con la búsqueda/filtro.
    """
    filtros = request.args
    vehiculos = VehiculoService.buscar_vehiculos(filtros)
    return jsonify([v.to_dict() for v in vehiculos]), 200

@vehiculos_bp.route('/<int:id>', methods=['GET'])
@token_requerido
def obtener_vehiculo(id):
    """
    Obtener vehículo por ID
    ---
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Vehículo encontrado
      404:
        description: Vehículo no encontrado
    """
    vehiculo = VehiculoService.obtener_por_id(id)
    if not vehiculo:
        return jsonify({'error': 'Vehículo no encontrado'}), 404
    
    return jsonify(vehiculo.to_dict()), 200

@vehiculos_bp.route('/<int:id>', methods=['PUT'])
@admin_requerido
def actualizar_vehiculo(id):
    """
    Actualizar vehículo (Solo ADMIN)
    ---
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
      - name: id
        in: path
        type: integer
        required: true
      - name: body
        in: body
        required: true
        schema:
          properties:
            placa:
              type: string
            marca:
              type: string
            modelo:
              type: string
            color:
              type: string
    responses:
      200:
        description: Vehículo actualizado
      403:
        description: No autorizado
      404:
        description: Vehículo no encontrado
    """
    data = request.get_json()
    vehiculo, error = VehiculoService.actualizar_vehiculo(id, data)
    
    if error:
        return jsonify({'errores': error}), 404
    
    return jsonify({
        'mensaje': 'Vehículo actualizado exitosamente',
        'vehiculo': vehiculo.to_dict()
    }), 200

@vehiculos_bp.route('/<int:id>', methods=['DELETE'])
@admin_requerido
def eliminar_vehiculo(id):
    """
    Eliminar vehículo (Solo ADMIN)
    ---
    parameters:
      - name: Authorization
        in: header
        type: string
        required: true
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Vehículo eliminado
      403:
        description: No autorizado
      404:
        description: Vehículo no encontrado
    """
    success, error = VehiculoService.eliminar_vehiculo(id)
    
    if not success:
        return jsonify({'errores': error}), 404
    
    return jsonify({'mensaje': 'Vehículo eliminado exitosamente'}), 200
