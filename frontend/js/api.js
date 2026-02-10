/**
 * api.js - Funciones para comunicarse con el API
 */

const API_BASE_URL = 'http://localhost:5000/api';

// Obtener token del localStorage
function getToken() {
    return localStorage.getItem('token');
}

// Obtener información del usuario
function getUsuarioInfo() {
    const usuario = localStorage.getItem('usuario');
    return usuario ? JSON.parse(usuario) : null;
}

// Headers para las peticiones autenticadas
function getAuthHeaders() {
    return {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${getToken()}`
    };
}

// ============================================
// AUTENTICACIÓN
// ============================================

async function login(email, password) {
    try {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email, password })
        });
        
        if (!response.ok) {
            let errorData;
            try {
                errorData = await response.json();
            } catch (e) {
                // Si la respuesta no es JSON (ej. un error 500 con HTML)
                throw new Error(`Error del servidor: ${response.status} ${response.statusText}`);
            }
            throw new Error(errorData.error || 'Error en login');
        }
        
        const data = await response.json();
        
        // Guardar token y datos de usuario
        localStorage.setItem('token', data.token);
        localStorage.setItem('usuario', JSON.stringify(data.usuario));
        
        return data;
    } catch (error) {
        console.error('Error en login:', error);
        throw error;
    }
}

async function registro(nombre, email, password) {
    try {
        const response = await fetch(`${API_BASE_URL}/auth/registro`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ nombre, email, password })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Error en registro');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error en registro:', error);
        throw error;
    }
}

function logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('usuario');
    // Redirección inteligente dependiendo de la ubicación del archivo
    if (window.location.pathname.includes('/pages/')) {
        window.location.href = '../login.html';
    } else {
        window.location.href = 'login.html';
    }
}

// ============================================
// VEHÍCULOS
// ============================================

async function crearVehiculo(datos) {
    try {
        const response = await fetch(`${API_BASE_URL}/vehiculos`, {
            method: 'POST',
            headers: getAuthHeaders(),
            body: JSON.stringify(datos)
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw error;
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error crear vehículo:', error);
        throw error;
    }
}

async function obtenerVehiculos() {
    try {
        const response = await fetch(`${API_BASE_URL}/vehiculos`, {
            method: 'GET',
            headers: getAuthHeaders()
        });
        
        if (!response.ok) {
            throw new Error('Error al obtener vehículos');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error obtener vehículos:', error);
        throw error;
    }
}

async function obtenerVehiculoPorId(id) {
    try {
        const response = await fetch(`${API_BASE_URL}/vehiculos/${id}`, {
            method: 'GET',
            headers: getAuthHeaders()
        });
        
        if (!response.ok) {
            throw new Error('Vehículo no encontrado');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error obtener vehículo:', error);
        throw error;
    }
}

async function actualizarVehiculo(id, datos) {
    try {
        const response = await fetch(`${API_BASE_URL}/vehiculos/${id}`, {
            method: 'PUT',
            headers: getAuthHeaders(),
            body: JSON.stringify(datos)
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw error;
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error actualizar vehículo:', error);
        throw error;
    }
}

async function eliminarVehiculo(id) {
    try {
        const response = await fetch(`${API_BASE_URL}/vehiculos/${id}`, {
            method: 'DELETE',
            headers: getAuthHeaders()
        });
        
        if (!response.ok) {
            throw new Error('Error al eliminar vehículo');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error eliminar vehículo:', error);
        throw error;
    }
}

async function buscarVehiculos(params) {
    try {
        const query = new URLSearchParams(params).toString();
        const response = await fetch(`${API_BASE_URL}/vehiculos/buscar?${query}`, {
            method: 'GET',
            headers: getAuthHeaders()
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Error al buscar vehículos');
        }

        const data = await response.json();
        return { vehiculos: data }; // Devolvemos un objeto similar a obtenerVehiculos

    } catch (error) {
        console.error('Error en buscarVehiculos:', error);
        throw error;
    }
}

// ============================================
// VALIDACIONES EN FRONTEND
// ============================================

function validarVehiculo(datos) {
    const errores = {};
    
    if (!datos.placa) {
        errores.placa = 'La placa es obligatoria';
    } else if (datos.placa.length > 10) {
        errores.placa = 'La placa no puede exceder 10 caracteres';
    }
    
    if (!datos.marca) {
        errores.marca = 'La marca es obligatoria';
    } else if (datos.marca.length < 2) {
        errores.marca = 'La marca debe tener al menos 2 caracteres';
    }
    
    if (!datos.modelo) {
        errores.modelo = 'El modelo es obligatorio';
    } else if (datos.modelo.length < 3) {
        errores.modelo = 'El modelo debe tener al menos 3 caracteres';
    }
    
    if (!datos.color) {
        errores.color = 'El color es obligatorio';
    }
    
    return errores;
}

function mostrarErrores(errores) {
    // Limpiar errores previos
    document.querySelectorAll('.error').forEach(el => el.textContent = '');
    
    // Mostrar nuevos errores
    for (const [campo, mensaje] of Object.entries(errores)) {
        const errorEl = document.getElementById(`${campo}Error`);
        if (errorEl) {
            errorEl.textContent = mensaje;
        }
    }
}

function limpiarErrores() {
    document.querySelectorAll('.error').forEach(el => el.textContent = '');
}

// Exportar funciones para poder usarlas en otros módulos (como los tests de Jest)
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        login,
        registro,
        logout,
        crearVehiculo,
        obtenerVehiculos,
        obtenerVehiculoPorId,
        actualizarVehiculo,
        eliminarVehiculo,
        buscarVehiculos,
        validarVehiculo
    };
}
