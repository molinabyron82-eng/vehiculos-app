/**
 * dashboard.js - Lógica del dashboard de vehículos
 */

let vehiculoEnEdicion = null;

// Inicializar dashboard
document.addEventListener('DOMContentLoaded', () => {
    // Verificar autenticación
    verificarAutenticacion();
    
    // Configurar elementos
    mostrarUsuarioEnNavbar();
    configurarLogout();
    cargarVehiculos();
    configurarModal();
    configurarBotonCrear();
    // configurarBusqueda(); // Descomentar cuando agregues los inputs en el HTML
});

// Helper para verificar si el usuario es ADMIN
function esAdmin() {
    const usuario = getUsuarioInfo();
    return usuario && usuario.rol === 'ADMIN';
}

// Cargar lista de vehículos
async function cargarVehiculos() {
    const usuario = getUsuarioInfo();
    
    try {
        if (esAdmin()) {
            // Mostrar panel de admin
            document.getElementById('adminPanel').style.display = 'block';
            
            const resultado = await obtenerVehiculos();
            mostrarVehiculosEnTabla(resultado.vehiculos);
        } else {
            // Mostrar panel de usuario
            document.getElementById('usuarioPanel').style.display = 'block';
            document.getElementById('crearVehiculoBtn').textContent = '+ Crear Mi Vehículo';
        }
    } catch (error) {
        console.error('Error cargando vehículos:', error);
    }
}

// Mostrar vehículos en tabla (ADMIN)
function mostrarVehiculosEnTabla(vehiculos) {
    const tbody = document.getElementById('vehiculosBody');
    tbody.innerHTML = '';

    if (!vehiculos || vehiculos.length === 0) {
        const fila = tbody.insertRow();
        const celda = fila.insertCell();
        celda.colSpan = 8;
        celda.textContent = 'No hay vehículos para mostrar.';
        celda.style.textAlign = 'center';
        return;
    }

    vehiculos.forEach(vehiculo => {
        const fila = tbody.insertRow();

        fila.insertCell().textContent = vehiculo.id;
        fila.insertCell().textContent = vehiculo.placa;
        fila.insertCell().textContent = vehiculo.marca;
        fila.insertCell().textContent = vehiculo.modelo;
        fila.insertCell().textContent = vehiculo.color;

        const estadoCell = fila.insertCell();
        estadoCell.innerHTML = `<span class="etiqueta ${vehiculo.estado.toLowerCase()}">${vehiculo.estado}</span>`;

        fila.insertCell().textContent = new Date(vehiculo.fechaCreacion).toLocaleDateString();

        const accionesCell = fila.insertCell();
        accionesCell.classList.add('acciones');

        const editButton = document.createElement('button');
        editButton.className = 'btn btn-editar';
        editButton.textContent = 'Editar';
        editButton.addEventListener('click', () => editarVehiculo(vehiculo.id));

        const deleteButton = document.createElement('button');
        deleteButton.className = 'btn btn-danger';
        deleteButton.textContent = 'Eliminar';
        deleteButton.addEventListener('click', () => confirmarEliminar(vehiculo.id));

        accionesCell.appendChild(editButton);
        accionesCell.appendChild(deleteButton);
    });
}

// Configurar botón de crear vehículo
function configurarBotonCrear() {
    const crearBtn = document.getElementById('crearVehiculoBtn');
    crearBtn.addEventListener('click', () => {
        vehiculoEnEdicion = null;
        document.getElementById('modalTitle').textContent = 'Crear Vehículo';
        document.getElementById('vehiculoForm').reset();
        limpiarErrores();
        abrirModal();
    });
}

// Configurar modal
function configurarModal() {
    const modal = document.getElementById('vehiculoModal');
    const closeBtn = document.querySelector('.close');
    const cancelBtn = document.getElementById('cancelBtn');
    
    closeBtn.addEventListener('click', cerrarModal);
    cancelBtn.addEventListener('click', cerrarModal);
    
    window.addEventListener('click', (e) => {
        if (e.target === modal) {
            cerrarModal();
        }
    });
    
    // Formulario
    document.getElementById('vehiculoForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        await guardarVehiculo();
    });
}

// Guardar vehículo (crear o actualizar)
async function guardarVehiculo() {
    const datos = {
        placa: document.getElementById('placa').value,
        marca: document.getElementById('marca').value,
        modelo: document.getElementById('modelo').value,
        color: document.getElementById('color').value,
        estado: document.getElementById('estado').value
    };
    
    // Validar
    const errores = validarVehiculo(datos);
    if (Object.keys(errores).length > 0) {
        mostrarErrores(errores);
        return;
    }
    
    limpiarErrores();
    
    try {
        if (vehiculoEnEdicion) {
            // Actualizar
            const resultado = await actualizarVehiculo(vehiculoEnEdicion, datos);
            alert('Vehículo actualizado exitosamente');
        } else {
            // Crear
            const resultado = await crearVehiculo(datos);
            alert('Vehículo creado exitosamente');
        }
        
        cerrarModal();
        cargarVehiculos();
        
    } catch (error) {
        if (error.errores) {
            mostrarErrores(error.errores);
        } else {
            alert('Error: ' + (error.message || 'No se pudo guardar el vehículo'));
        }
    }
}

// Editar vehículo
async function editarVehiculo(id) {
    if (!esAdmin()) {
        alert('No tienes permisos para editar vehículos');
        return;
    }
    
    try {
        const vehiculo = await obtenerVehiculoPorId(id);
        
        vehiculoEnEdicion = id;
        document.getElementById('modalTitle').textContent = 'Editar Vehículo';
        document.getElementById('placa').value = vehiculo.placa;
        document.getElementById('marca').value = vehiculo.marca;
        document.getElementById('modelo').value = vehiculo.modelo;
        document.getElementById('color').value = vehiculo.color;
        document.getElementById('estado').value = vehiculo.estado;
        
        limpiarErrores();
        abrirModal();
        
    } catch (error) {
        alert('Error al cargar el vehículo');
    }
}

// Confirmar eliminación
function confirmarEliminar(id) {
    if (!esAdmin()) {
        alert('No tienes permisos para eliminar vehículos');
        return;
    }
    
    if (confirm('¿Estás seguro de que deseas eliminar este vehículo?')) {
        eliminarVehiculoConfirmado(id);
    }
}

// Eliminar vehículo confirmado
async function eliminarVehiculoConfirmado(id) {
    try {
        await eliminarVehiculo(id);
        alert('Vehículo eliminado exitosamente');
        cargarVehiculos();
    } catch (error) {
        alert('Error al eliminar el vehículo');
    }
}

// Funciones del modal
function abrirModal() {
    document.getElementById('vehiculoModal').style.display = 'flex';
}

function cerrarModal() {
    document.getElementById('vehiculoModal').style.display = 'none';
    document.getElementById('vehiculoForm').reset();
    limpiarErrores();
}

/**
 * Ejemplo de cómo configurar la búsqueda.
 * Necesitarás añadir un input de búsqueda y un select para el estado en tu dashboard.html
 * <input type="text" id="searchInput" placeholder="Buscar por placa, marca...">
 * <select id="estadoFilter">
 *   <option value="">Todos los estados</option>
 *   <option value="Activo">Activo</option>
 *   <option value="Inactivo">Inactivo</option>
 * </select>
 */
function configurarBusqueda() {
    const searchInput = document.getElementById('searchInput');
    const estadoFilter = document.getElementById('estadoFilter');

    const buscar = async () => {
        const params = {
            termino: searchInput.value,
            estado: estadoFilter.value
        };
        const resultado = await buscarVehiculos(params);
        mostrarVehiculosEnTabla(resultado.vehiculos);
    };

    searchInput.addEventListener('input', buscar);
    estadoFilter.addEventListener('change', buscar);
}
