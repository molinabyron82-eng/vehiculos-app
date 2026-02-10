# 🚀 GUÍA DE INSTALACIÓN Y EJECUCIÓN

## Requisitos Previos

- Python 3.8+ instalado
- Git instalado (opcional)
- Un navegador web

## Paso 1: Instalar Dependencias del Backend

```bash
# Navegar a la carpeta backend
cd backend

# Crear entorno virtual (recomendado)
python -m venv venv

# Activar entorno virtual
# En Windows (Command Prompt):
venv\Scripts\activate

# En Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# Instalar dependencias (¡Paso crucial!)
# Esto instala Flask, SQLAlchemy, etc. dentro del entorno virtual.
pip install -r requirements.txt
```

## Paso 2: Configurar Variables de Entorno

```bash
# En la carpeta backend, copiar el archivo .env.example a .env
cp .env.example .env

# Editar .env si es necesario (por defecto está bien para desarrollo)
```

## Paso 3: Ejecutar el Backend

```bash
# Desde la carpeta backend (con venv activado)
python run.py
```

Deberías ver:
```
* Running on http://0.0.0.0:5000
* WARNING in app.run()
```

✅ El API está corriendo en: **http://localhost:5000**

📚 Swagger está disponible en: **http://localhost:5000/apidocs**

## Paso 4: Abrir el Frontend

### Opción A: Abrir directamente en el navegador

```
file:///C:/Users/byron/Documents/Vehiculos-app/frontend/login.html
```

### Opción B: Usar servidor local de Python

```bash
# En otra terminal, navegar a frontend
cd frontend

# Ejecutar servidor
python -m http.server 8000

# Luego abrir:
http://localhost:8000/login.html
```

## Paso 5: Probar la Aplicación

### Credenciales de Prueba

**Usuario ADMIN:**
- Email: `admin@example.com`
- Contraseña: `admin123`

**Usuario USUARIO:**
- Email: `usuario@example.com`
- Contraseña: `usuario123`

### Flujo de Prueba

1. Abre login.html
2. Ingresa credenciales ADMIN
3. Deberías ver el dashboard con:
   - Tabla de todos los vehículos
   - Botón "Crear Vehículo"
   - Opciones de editar/eliminar

4. Regístrate como nuevo usuario
5. Ingresa como usuario USUARIO
6. Verás panel limitado (solo crear vehículos)

---

## 🔧 Estructura de Carpetas para Ejecutar

```
C:\Users\byron\Documents\Vehiculos-app\
├── backend/                    ← cd backend && python run.py
├── frontend/                   ← Abre en navegador
├── README.md
└── ESTRUCTURA.md
```

---

## ❌ Troubleshooting

### Error: "ModuleNotFoundError: No module named 'flask'"
```bash
# Asegúrate de tener el venv activado
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Vuelve a instalar
pip install -r requirements.txt
```

### Error: "Port 5000 already in use"
```bash
# El puerto 5000 ya está en uso por otra app
# Opción 1: Cierra la otra aplicación
# Opción 2: Cambia el puerto en run.py
# app.run(port=5001)
```

### Error: CORS - "Acceso denegado desde el navegador"
- Asegúrate que el backend está corriendo
- Verifica que la URL del API es: `http://localhost:5000`

### El login falla
- Verifica que escribiste bien el email y contraseña
- Revisa la consola del navegador (F12 → Network) para ver el error completo

---

## 📝 Próximos Pasos (Opcionales)

### 1. Usar Base de Datos Real (PostgreSQL)

En `backend/app/config/config.py`:

```python
class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = 'postgresql://user:password@localhost:5432/vehiculos_db'
```

### 2. Deployar a la Nube (Heroku, Render, etc.)

```bash
# Crear Procfile
echo "web: python run.py" > Procfile

# Crear runtime.txt
echo "python-3.9.16" > runtime.txt

# Git push a Heroku
git push heroku main
```

### 3. Agregar Tests

```bash
cd backend
python -m pytest tests/
```

### 4. Usar Alembic para Migraciones

```bash
alembic init migrations
alembic revision --autogenerate -m "create tables"
alembic upgrade head
```

---

## 📖 Documentación Adicional

- README.md → Información general
- ESTRUCTURA.md → Explicación de folders y archivos
- Código comentado en cada archivo

¡Listo para desarrollar! 🎉
