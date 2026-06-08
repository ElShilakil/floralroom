-- Schema inicial para Floral Room
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    role VARCHAR(20) NOT NULL CHECK (role IN ('admin', 'employee')),
    password_hash TEXT NOT NULL,
    pin_hash TEXT, -- Solo para empleados
    initials VARCHAR(5),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Usuario semilla (Contraseña Maestra inicial: Admin123!)
-- NIP semilla para empleado: 123456
-- Nota: En un entorno real, estos hashes se generarían con bcrypt
-- Insertaremos ejemplos para la demostración
INSERT INTO users (username, role, password_hash, pin_hash, initials) 
VALUES 
('administrador', 'admin', '$2b$12$K3mFh7.7H7.7H7.7H7.7Hu7H7.7H7.7H7.7H7.7H7.7H7.7H7.7H', NULL, 'AD'),
('empleado1', 'employee', '$2b$12$K3mFh7.7H7.7H7.7H7.7Hu7H7.7H7.7H7.7H7.7H7.7H7.7H7.7H', '$2b$12$K3mFh7.7H7.7H7.7H7.7Hu7H7.7H7.7H7.7H7.7H7.7H7.7H7.7H', 'E1');
