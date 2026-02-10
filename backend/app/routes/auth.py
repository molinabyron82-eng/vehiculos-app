from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from app.models.usuario import Usuario
from app import db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Login de usuario
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          properties:
            email:
              type: string
              example: admin@example.com
            password:
              type: string
              example: password123
    responses:
      200:
        description: Login exitoso, retorna token JWT
      401:
        description: Credenciales inválidas
    """
    data = request.get_json()
    
    if not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email y contraseña requeridos'}), 400
    
    usuario = Usuario.query.filter_by(email=data['email']).first()
    
    if not usuario or not usuario.check_password(data['password']):
        return jsonify({'error': 'Credenciales inválidas'}), 401
    
    token = create_access_token(
        identity=usuario.id,
        additional_claims={'rol': usuario.rol, 'email': usuario.email}
    )
    
    return jsonify({
        'token': token,
        'usuario': usuario.to_dict()
    }), 200

@auth_bp.route('/registro', methods=['POST'])
def registro():
    """
    Registro de nuevo usuario
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          properties:
            nombre:
              type: string
            email:
              type: string
            password:
              type: string
    responses:
      201:
        description: Usuario creado exitosamente
      400:
        description: Datos inválidos
    """
    data = request.get_json()
    
    if not all([data.get('nombre'), data.get('email'), data.get('password')]):
        return jsonify({'error': 'Nombre, email y contraseña son requeridos'}), 400
    
    if Usuario.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'El email ya está registrado'}), 409
    
    usuario = Usuario(
        nombre=data['nombre'],
        email=data['email'],
        rol='USUARIO'
    )
    usuario.set_password(data['password'])
    
    db.session.add(usuario)
    db.session.commit()
    
    return jsonify({
        'mensaje': 'Usuario registrado exitosamente',
        'usuario': usuario.to_dict()
    }), 201
