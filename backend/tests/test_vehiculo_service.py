import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.exc import IntegrityError

from app.services.vehiculo_service import VehiculoService
from app import create_app
from app.models.vehiculo import Vehiculo

@patch('app.services.vehiculo_service.db')
def test_crear_vehiculo_exitoso(mock_db):
    """
    Prueba la creación exitosa de un vehículo.
    Verifica que se llame a `db.session.add` y `db.session.commit`.
    """
    # Datos de entrada
    datos_vehiculo = {'placa': 'NEW123', 'marca': 'Test', 'modelo': 'Model', 'color': 'Blue'}
    
    # Ejecutar el método del servicio
    vehiculo, error = VehiculoService.crear_vehiculo(datos_vehiculo)
    
    # Verificaciones (Assertions)
    assert error is None
    assert vehiculo is not None
    assert vehiculo.placa == 'NEW123'
    mock_db.session.add.assert_called_once()
    mock_db.session.commit.assert_called_once()


@patch('app.services.vehiculo_service.db')
def test_crear_vehiculo_placa_duplicada(mock_db):
    """
    Prueba el caso de error cuando se intenta crear un vehículo con una placa duplicada.
    Simula una `IntegrityError` de la base de datos.
    """
    # Configurar el mock para que lance una excepción de integridad
    mock_db.session.commit.side_effect = IntegrityError("duplicate key", "params", "orig")
    
    datos_vehiculo = {'placa': 'DUP123', 'marca': 'Test', 'modelo': 'Model', 'color': 'Red'}
    
    # Ejecutar el método del servicio
    vehiculo, error = VehiculoService.crear_vehiculo(datos_vehiculo)
    
    # Verificaciones
    assert vehiculo is None
    assert error is not None
    assert 'placa' in error
    assert error['placa'] == 'La placa ya existe'
    mock_db.session.rollback.assert_called_once()


def test_buscar_vehiculos_sin_filtros(mocker):
    """Prueba que la búsqueda sin filtros llama a Vehiculo.query.all()"""
    # Mockear la clase Vehiculo dentro del módulo del servicio para evitar
    # la necesidad de un contexto de aplicación de Flask.
    mock_vehiculo_class = MagicMock()
    mocker.patch('app.services.vehiculo_service.Vehiculo', mock_vehiculo_class)

    # Ejecutar el método del servicio
    VehiculoService.buscar_vehiculos({})

    # Verificar que se llamó a `all()` sobre el objeto `query` del mock
    mock_vehiculo_class.query.all.assert_called_once()