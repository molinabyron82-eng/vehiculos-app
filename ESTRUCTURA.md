# 🚗 ESTRUCTURA DEL PROYECTO - SISTEMA DE GESTIÓN DE VEHÍCULOS

## 📂 ÁRBOL DE CARPETAS

```
Vehiculos-app/
│
├── 📁 backend/                              ← API REST (Python + Flask)
│   ├── 📁 app/
│   │   ├── __init__.py                      ⭐ Inicializa la aplicación Flask
│   │   │
│   │   ├── 📁 models/                       → MODELOS (ORM - Base de datos)
│   │   │   ├── __init__.py
│   │   │   ├── vehiculo.py                  → Clase Vehiculo
│   │   │   └── usuario.py                   → Clase Usuario
│   │   │
│   │   ├── 📁 routes/                       → RUTAS/ENDPOINTS (API REST)
│   │   │   ├── __init__.py
│   │   │   ├── auth.py                      → POST /login, POST /registro
│   │   │   └── vehiculos.py                 → CRUD endpoints
│   │   │
│   │   ├── 📁 services/                     → LÓGICA DE NEGOCIO
│   │   │   └── vehiculo_service.py          → Operaciones sobre vehículos
│   │   │
│   │   ├── 📁 schemas/                      → VALIDACIONES
│   │   │   └── vehiculo_schema.py           → Validar datos de entrada
│   │   │
│   │   ├── 📁 utils/                        → UTILIDADES
│   │   │   └── decorators.py                → @token_requerido, @admin_requerido
│   │   │
│   │   ├── 📁 config/                       → CONFIGURACIÓN
│   │   │   └── config.py                    → Configs dev/prod
│   │   │
│   │   └── 📁 middleware/                   → MIDDLEWARE (opcional)
│   │
│   ├── 📁 migrations/                       → Migraciones de BD (Alembic)
│   ├── 📁 tests/                            → Tests unitarios
│   ├── run.py                               ⭐ Archivo para ejecutar: python run.py
│   ├── requirements.txt                     → Dependencias: pip install -r requirements.txt
│   └── .env.example                         → Ejemplo de variables de entorno
│
├── 📁 frontend/                             ← INTERFAZ WEB (HTML+CSS+JS)
│   ├── login.html                           ⭐ Página de login
│   ├── index.html                           → Página de inicio
│   │
│   ├── 📁 pages/                            → Páginas adicionales
│   │   ├── registro.html                    → Formulario de registro
│   │   └── dashboard.html                   ⭐ Panel principal (ADMIN/USUARIO)
│   │
│   ├── 📁 css/
│   │   └── styles.css                       → Estilos de toda la app
│   │
│   └── 📁 js/                               → JavaScript (lógica del frontend)
│       ├── api.js                           → Funciones para llamar API
│       ├── auth.js                          → Lógica de login/logout
│       └── dashboard.js                     → Lógica del dashboard
│
├── README.md                                → Documentación
└── .gitignore                               → Archivos a ignorar en git
```

---

## 📋 ¿DÓNDE VA CADA CÓDIGO?

| Código | Ubicación | Archivo |
|--------|-----------|---------|
| Clase Vehiculo (ORM) | Backend → Modelos | `app/models/vehiculo.py` |
| Clase Usuario (ORM) | Backend → Modelos | `app/models/usuario.py` |
| Endpoint POST /vehiculos | Backend → Rutas | `app/routes/vehiculos.py` |
| Endpoint GET /vehiculos | Backend → Rutas | `app/routes/vehiculos.py` |
| Endpoint PUT /vehiculos/{id} | Backend → Rutas | `app/routes/vehiculos.py` |
| Endpoint DELETE /vehiculos/{id} | Backend → Rutas | `app/routes/vehiculos.py` |
| Lógica crear vehículo | Backend → Servicios | `app/services/vehiculo_service.py` |
| Validar vehículo | Backend → Esquemas | `app/schemas/vehiculo_schema.py` |
| Decorador @admin_requerido | Backend → Utils | `app/utils/decorators.py` |
| Configuración BD | Backend → Config | `app/config/config.py` |
| Formulario de login | Frontend → HTML | `login.html` |
| Formulario de registro | Frontend → HTML | `pages/registro.html` |
| Dashboard (tabla/grid) | Frontend → HTML | `pages/dashboard.html` |
| Llamadas al API | Frontend → JS | `js/api.js` |
| Lógica login/logout | Frontend → JS | `js/auth.js` |
| Lógica CRUD vehículos | Frontend → JS | `js/dashboard.js` |
| Estilos CSS | Frontend → CSS | `css/styles.css` |

---

## 🔄 FLUJO DE DATOS

### 1️⃣ LOGIN
```
login.html → auth.js (login) → api.js → API: POST /auth/login 
→ auth.py → Usuario.check_password() → Token JWT → localStorage
```

### 2️⃣ CREAR VEHÍCULO
```
dashboard.html → js/dashboard.js → Modal Form → validarVehiculo() 
→ api.js: crearVehiculo() → API: POST /vehiculos + JWT
→ vehiculos.py (@token_requerido) → VehiculoService.crear_vehiculo()
→ Vehiculo model → BD → response JSON → update tabla
```

### 3️⃣ LISTAR VEHÍCULOS (ADMIN)
```
dashboard.html (carga) → js/dashboard.js: cargarVehiculos()
→ verifica rol (ADMIN) → api.js: obtenerVehiculos()
→ API: GET /vehiculos + JWT → vehiculos.py (@admin_requerido)
→ VehiculoService.obtener_todos() → BD query
→ response JSON → mostrarVehiculosEnTabla()
```

### 4️⃣ EDITAR VEHÍCULO (ADMIN)
```
dashboard.html (click Editar) → js/dashboard.js: editarVehiculo(id)
→ Modal con datos → submit → guardarVehiculo()
→ api.js: actualizarVehiculo(id, datos) → API: PUT /vehiculos/{id}
→ vehiculos.py (@admin_requerido) → VehiculoService.actualizar_vehiculo()
→ BD update → response → reload tabla
```

### 5️⃣ ELIMINAR VEHÍCULO (ADMIN)
```
dashboard.html (click Eliminar) → confirm → js/dashboard.js
→ api.js: eliminarVehiculo(id) → API: DELETE /vehiculos/{id}
→ vehiculos.py (@admin_requerido) → VehiculoService.eliminar_vehiculo()
→ BD delete → response → reload tabla
```

---

## 🚀 COMANDOS PARA EJECUTAR

### Backend
```bash
cd backend
pip install -r requirements.txt      # Instalar dependencias
python run.py                        # Ejecutar servidor
```
- API: http://localhost:5000
- Swagger: http://localhost:5000/apidocs

### Frontend
```bash
# Opción 1: Abrir directamente
file:///C:/Users/byron/Documents/Vehiculos-app/frontend/login.html

# Opción 2: Con servidor local
cd frontend
python -m http.server 8000
# Luego abrir: http://localhost:8000/login.html
```

---

## 🔐 AUTENTICACIÓN JWT

### Token en requests:
```
Header: Authorization: Bearer <token>
```

### Roles:
- **ADMIN**: Acceso total (CRUD completo)
- **USUARIO**: Solo crear vehículos

### Test credentials:
```
Email: admin@example.com
Password: admin123

Email: usuario@example.com
Password: usuario123
```

---

## 📦 TECNOLOGÍAS

### Backend
- **Flask** - Framework web
- **SQLAlchemy** - ORM
- **Flask-JWT-Extended** - Autenticación JWT
- **Flasgger** - Swagger/OpenAPI
- **SQLite** - Base de datos (desarrollo)

### Frontend
- **HTML5** - Estructura
- **CSS3** - Estilos
- **JavaScript Vanilla** - Lógica

---

## ✅ CHECKLIST

- [ ] Instalar dependencias backend: `pip install -r requirements.txt`
- [ ] Ejecutar API: `python run.py`
- [ ] Abrir login frontend en navegador
- [ ] Probar login (admin@example.com / admin123)
- [ ] Probar crear vehículo
- [ ] Probar listar vehículos (solo ADMIN)
- [ ] Probar editar vehículo (solo ADMIN)
- [ ] Probar eliminar vehículo (solo ADMIN)
- [ ] Ver Swagger en http://localhost:5000/apidocs
