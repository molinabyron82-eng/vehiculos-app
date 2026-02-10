import http from 'k6/http';
import { check, sleep, group } from 'k6';
import { SharedArray } from 'k6/data';

const API_BASE_URL = 'http://localhost:5000/api';

// --- Opciones de la prueba ---
export const options = {
  stages: [
    { duration: '30s', target: 10 }, // Simula 10 usuarios durante 30s
    { duration: '1m', target: 20 },  // Escala a 20 usuarios durante 1m
    { duration: '20s', target: 0 },   // Reduce a 0
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],   // Tasa de errores < 1%
    http_req_duration: ['p(95)<500'], // 95% de las peticiones deben ser < 500ms
  },
};

// --- Datos de prueba ---
const users = new SharedArray('users', function () {
    return [
        { email: 'admin@example.com', password: 'admin123', rol: 'ADMIN' },
        { email: 'usuario@example.com', password: 'usuario123', rol: 'USUARIO' },
    ];
});

// --- Función de Setup (se ejecuta una vez) ---
export function setup() {
    const tokens = {};
    users.forEach(user => {
        const res = http.post(`${API_BASE_URL}/auth/login`, JSON.stringify({ email: user.email, password: user.password }), {
            headers: { 'Content-Type': 'application/json' },
        });
        check(res, { [`Login ${user.rol} successful`]: (r) => r.status === 200 });
        if (res.status === 200) {
            tokens[user.rol] = res.json('token');
        }
    });
    if (!tokens.ADMIN || !tokens.USUARIO) {
        throw new Error('Login failed during setup, cannot proceed with the test.');
    }
    return tokens;
}

// --- Escenario principal (se ejecuta por cada VU) ---
export default function (tokens) {
    const adminToken = tokens.ADMIN;
    const userToken = tokens.USUARIO;
    const authHeaders = (token) => ({ headers: { 'Authorization': `Bearer ${token}` } });

    group('Admin Actions', function () {
        const res = http.get(`${API_BASE_URL}/vehiculos`, authHeaders(adminToken));
        check(res, { 'Admin can list vehicles': (r) => r.status === 200 });
        sleep(1);
    });

    group('User Actions', function () {
        const placa = `TEST${Math.floor(Math.random() * 100000)}`;
        const payload = JSON.stringify({
            placa: placa,
            marca: 'K6-Test',
            modelo: 'Carga',
            color: 'Rojo'
        });
        const params = { headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${userToken}` } };
        
        const res = http.post(`${API_BASE_URL}/vehiculos`, payload, params);
        check(res, { 'User can create vehicle': (r) => r.status === 201 });
        sleep(2);
    });
}