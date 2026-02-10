/**
 * auth.js - Lógica de autenticación y sesión de usuario
 */

/**
 * MODO DE DESARROLLO:
 * Para evitar iniciar sesión repetidamente, esta variable está en `true`.
 * Esto creará una sesión de ADMIN falsa para poder ver la UI del dashboard directamente.
 * IMPORTANTE: Las llamadas al API (crear, editar, etc.) fallarán porque el token no es real.
 *
 * >> Para que todo funcione, inicia sesión una vez como admin@example.com / admin123.
 *    Luego, puedes volver a esta página directamente y todo funcionará.
 */
const MODO_DEV_SIN_LOGIN = true;

/**
 * Verifica si el usuario está autenticado.
 * Si no hay token y no estamos en una página pública, redirige al login.
 * Si estamos en modo de desarrollo, crea una sesión falsa de ADMIN para ver la UI.
 */
function verificarAutenticacion() {
    const token = getToken(); // Función de api.js

    if (!token) {
        const paginaActual = window.location.pathname.split('/').pop();
        const esPaginaPublica = ['login.html', 'registro.html'].includes(paginaActual);

        if (MODO_DEV_SIN_LOGIN && !esPaginaPublica) {
            console.warn("MODO DESARROLLO: Creando sesión de ADMIN por defecto para visualizar la UI. Las llamadas al API fallarán. Inicia sesión para obtener un token real.");
            const fakeToken = 'dev-admin-token-fake-para-ver-ui';
            const fakeAdminUser = {
                id: 1,
                nombre: "Admin (Dev)",
                email: "admin@dev.com",
                rol: "ADMIN"
            };
            localStorage.setItem('token', fakeToken);
            localStorage.setItem('usuario', JSON.stringify(fakeAdminUser));
        } else if (!esPaginaPublica) {
            window.location.href = '../login.html'; // Corregido para funcionar desde /pages/
        }
    }
}

function mostrarUsuarioEnNavbar() {
    const usuarioInfo = getUsuarioInfo(); // Función de api.js
    // Soportar ambas convenciones de id: 'userInfo' (dashboard.html) y 'usuario-info'
    const userDisplay = document.getElementById('userInfo') || document.getElementById('usuario-info');
    if (userDisplay && usuarioInfo) {
        userDisplay.textContent = `Hola, ${usuarioInfo.nombre} (${usuarioInfo.rol})`;
    }
}

function configurarLogout() {
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', () => {
            logout(); // Función de api.js
        });
    }
}