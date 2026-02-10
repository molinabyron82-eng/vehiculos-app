# Sistema Web de Gestión de Vehículos

## Estructura del Proyecto

### Backend (Python + Flask)

```
backend/
├── app/
│   ├── __init__.py              # Inicialización de la app Flask
│   ├── models/
│   │   ├── __init__.py
│   │   ├── vehiculo.py          # Modelo de Vehículo (ORM)
│   │   └── usuario.py           # Modelo de Usuario
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py              # Endpoints de login/registro
│   │   └── vehiculos.py         # Endpoints CRUD de vehículos
│   ├── schemas/
│   │   └── vehiculo_schema.py   # Validaciones de datos
│   ├── services/
│   │   └── vehiculo_service.py  # Lógica de negocio
│   ├── middleware/
│   │   └── auth_middleware.py   # Middleware de autenticación (opcional)
│   ├── utils/
│   │   └── decorators.py        # Decoradores para JWT
│   └── config/
│       └── config.py            # Configuraciones
├── migrations/                  # Migraciones de BD (Alembic)
├── run.py                       # Archivo principal para ejecutar la app
├── requirements.txt             # Dependencias
└── .env.example                 # Variables de entorno
```

### Frontend (HTML + CSS + JavaScript)

```
frontend/
├── index.html                   # Página principal
├── login.html                   # Página de login
├── pages/
│   ├── registro.html            # Página de registro
│   └── dashboard.html           # Panel de control
├── css/
│   └── styles.css               # Estilos generales
└── js/
    ├── api.js                   # Funciones para comunicar con API
    ├── auth.js                  # Lógica de autenticación
    └── dashboard.js             # Lógica del dashboard
```

---

## ¿Dónde va cada clase y código?

### 1. **MODELOS (Backend) - `app/models/`**

Aquí van las clases que representan las entidades de la base de datos.

- **vehiculo.py**: Clase `Vehiculo` con atributos (id, placa, marca, modelo, color, estado, fechaCreacion)
- **usuario.py**: Clase `Usuario` con atributos (id, nombre, email, password, rol)

### 2. **RUTAS/ENDPOINTS (Backend) - `app/routes/`**

Aquí van los endpoints del API (los métodos POST, GET, PUT, DELETE)

- **auth.py**: 
  - `POST /api/auth/login`
  - `POST /api/auth/registro`

- **vehiculos.py**:
  - `POST /api/vehiculos` - Crear vehículo
  - `GET /api/vehiculos` - Listar todos (solo ADMIN)
  - `GET /api/vehiculos/{id}` - Obtener por ID
  - `PUT /api/vehiculos/{id}` - Actualizar (solo ADMIN)
  - `DELETE /api/vehiculos/{id}` - Eliminar (solo ADMIN)

### 3. **SERVICIOS (Backend) - `app/services/`**

Aquí va la lógica de negocio (operaciones sobre los datos)

- **vehiculo_service.py**:
  - `crear_vehiculo(data)`
  - `obtener_todos()`
  - `obtener_por_id(id)`
  - `actualizar_vehiculo(id, data)`
  - `eliminar_vehiculo(id)`

### 4. **ESQUEMAS (Backend) - `app/schemas/`**

Aquí van las validaciones de datos

- **vehiculo_schema.py**:
  - `validar_creacion(data)` - Validar al crear
  - `validar_actualizacion(data)` - Validar al actualizar

### 5. **UTILIDADES (Backend) - `app/utils/`**

Herramientas y funciones auxiliares

- **decorators.py**:
  - `@token_requerido` - Decorador para proteger endpoints
  - `@admin_requerido` - Decorador para solo ADMIN

### 6. **CONFIGURACIÓN (Backend) - `app/config/`**

Configuraciones de la aplicación

- **config.py**:
  - `DevelopmentConfig` - Configuración de desarrollo
  - `ProductionConfig` - Configuración de producción

### 7. **FRONTEND - `frontend/html`**

Páginas HTML

- **login.html** - Formulario de login
- **pages/registro.html** - Formulario de registro
- **pages/dashboard.html** - Panel principal con tabla/grid de vehículos

### 8. **FRONTEND - `frontend/js/`**

Lógica JavaScript

- **api.js**: Funciones para llamar al API REST
  - `login(email, password)`
  - `registro(nombre, email, password)`
  - `crearVehiculo(datos)`
  - `obtenerVehiculos()`
  - `actualizarVehiculo(id, datos)`
  - `eliminarVehiculo(id)`
  - `validarVehiculo(datos)` - Validaciones del lado cliente

- **auth.js**: Manejo de autenticación
  - Verificar si está logeado
  - Mostrar/ocultar elementos según rol
  - Logout

- **dashboard.js**: Lógica del dashboard
  - Cargar y mostrar vehículos
  - Crear, editar, eliminar vehículos
  - Mostrar modal para formulario

### 9. **FRONTEND - `frontend/css/`**

- **styles.css**: Todos los estilos de la aplicación

---

## Flujo de la Aplicación

### 1. **Login**
```
Frontend (login.html) 
  → submit formulario 
  → js/auth.js (login())
  → API: POST /api/auth/login
  → Backend (auth.py)
  → Guardas token en localStorage
  → Redirige a dashboard
```

### 2. **Crear Vehículo**
```
Frontend (dashboard.html)
  → click "Crear Vehículo"
  → abre modal con formulario
  → submit formulario
  → js/dashboard.js (guardarVehiculo())
  → valida datos con js/api.js (validarVehiculo())
  → llama API: POST /api/vehiculos
  → Backend (vehiculos.py)
  → VehiculoService.crear_vehiculo()
  → Guarda en BD
  → Retorna resultado
```

### 3. **Listar Vehículos (ADMIN)**
```
Frontend (dashboard.html)
  → carga la página
  → js/dashboard.js (cargarVehiculos())
  → verifica rol
  → si es ADMIN → llama API: GET /api/vehiculos
  → Backend (vehiculos.py) con @admin_requerido
  → VehiculoService.obtener_todos()
  → Retorna lista
  → js/dashboard.js (mostrarVehiculosEnTabla())
  → renderiza tabla
```

---

## Instrucciones para Ejecutar

### Backend
```bash
cd backend
pip install -r requirements.txt
python run.py
```

El API estará en: `http://localhost:5000`
Swagger estará en: `http://localhost:5000/apidocs`

### Frontend
```bash
# Abre directamente en el navegador:
file:///C:/Users/byron/Documents/Vehiculos-app/frontend/login.html

# O usa un servidor local (opcional):
cd frontend
python -m http.server 8000
# Luego abre: http://localhost:8000/login.html
```

---

## Notas Importantes

1. **BD**: Por defecto usa SQLite (`vehiculos.db`). Cambia en `config.py` para PostgreSQL
2. **JWT**: El token se envía en header: `Authorization: Bearer <token>`
3. **CORS**: La app acepta requests desde `http://localhost:3000`
4. **Validaciones**: Se hacen tanto en backend como en frontend
5. **Roles**: ADMIN tiene acceso total; USUARIO solo puede crear

¡Listo! Tu proyecto está completamente estructurado y listo para desarrollar.
