"""
Esquemas de validación para Vehículos
"""

class VehiculoSchema:
    """Esquema para validar datos de vehículos"""
    
    @staticmethod
    def validar_creacion(data):
        """Validar datos para crear vehículo"""
        errores = {}
        
        if not data.get('placa'):
            errores['placa'] = 'La placa es obligatoria'
        elif len(str(data.get('placa', ''))) > 10:
            errores['placa'] = 'La placa no puede exceder 10 caracteres'
        
        if not data.get('marca'):
            errores['marca'] = 'La marca es obligatoria'
        elif len(str(data.get('marca', ''))) < 2:
            errores['marca'] = 'La marca debe tener al menos 2 caracteres'
        
        if not data.get('modelo'):
            errores['modelo'] = 'El modelo es obligatorio'
        elif len(str(data.get('modelo', ''))) < 3:
            errores['modelo'] = 'El modelo debe tener al menos 3 caracteres'
        
        if not data.get('color'):
            errores['color'] = 'El color es obligatorio'
        
        return errores
    
    @staticmethod
    def validar_actualizacion(data):
        """Validar datos para actualizar vehículo"""
        return VehiculoSchema.validar_creacion(data)
