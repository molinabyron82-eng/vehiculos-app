"""
Tests para el API de Vehículos
Mantener en backend/tests/
"""

import unittest
import json
from app import create_app, db
from app.models import Usuario, Vehiculo


class TestVehiculos(unittest.TestCase):
    
    def setUp(self):
        """Configurar antes de cada test"""
        self.app = create_app('testing')
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
            
            # Crear usuario de prueba
            usuario = Usuario(
                nombre='Test User',
                email='test@example.com',
                rol='ADMIN'
            )
            usuario.set_password('password123')
            db.session.add(usuario)
            db.session.commit()
    
    def tearDown(self):
        """Limpiar después de cada test"""
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
    
    def test_crear_vehiculo(self):
        """Test crear vehículo"""
        # Primero login
        response = self.client.post('/api/auth/login', 
            json={'email': 'test@example.com', 'password': 'password123'}
        )
        token = response.json['token']
        
        # Crear vehículo
        response = self.client.post('/api/vehiculos',
            json={
                'placa': 'ABC123',
                'marca': 'Toyota',
                'modelo': 'Corolla',
                'color': 'Blanco'
            },
            headers={'Authorization': f'Bearer {token}'}
        )
        
        assert response.status_code == 201
        assert 'vehiculo' in response.json


if __name__ == '__main__':
    unittest.main()
