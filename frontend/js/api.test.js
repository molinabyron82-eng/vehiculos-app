// Importar las funciones a probar
const { login } = require('./api.js');

// Mockear fetch, que es una función del navegador
const fetchMock = require('jest-fetch-mock');
fetchMock.enableMocks();

describe('Función de Login en api.js', () => {

    // Antes de cada prueba, limpiar los mocks y el localStorage
    beforeEach(() => {
        fetch.resetMocks();
        localStorage.clear(); // jest-environment-jsdom proporciona un mock de localStorage
    });

    test('debería guardar el token y el usuario en localStorage en un login exitoso', async () => {
        // 1. Preparar la respuesta simulada del API
        const mockResponse = {
            token: 'jwt-test-token-123',
            usuario: { id: 1, nombre: 'Test User', rol: 'ADMIN' }
        };
        fetch.mockResponseOnce(JSON.stringify(mockResponse));

        // 2. Ejecutar la función que queremos probar
        await login('test@test.com', 'password');

        // 3. Verificar que todo funcionó como se esperaba
        expect(fetch).toHaveBeenCalledWith('http://localhost:5000/api/auth/login', expect.any(Object));
        expect(localStorage.getItem('token')).toBe('jwt-test-token-123');
        expect(JSON.parse(localStorage.getItem('usuario')).rol).toBe('ADMIN');
    });

    test('debería lanzar un error si las credenciales son incorrectas', async () => {
        // 1. Preparar una respuesta de error del API
        fetch.mockResponseOnce(JSON.stringify({ error: 'Credenciales inválidas' }), { status: 401 });

        // 2. Verificar que la función `login` lanza una excepción con el mensaje correcto
        await expect(login('user', 'wrongpass')).rejects.toThrow('Credenciales inválidas');
        expect(localStorage.getItem('token')).toBeNull(); // Verificar que no se guardó nada
    });
});