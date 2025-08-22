use coworking;

INSERT INTO users (nombre, email, password_hash, rol) VALUES
('Ana Pérez', 'ana.perez@example.com', 'hashed_password_1', 'user'),
('Juan Gómez', 'juan.gomez@example.com', 'hashed_password_2', 'user'),
('Laura Martínez', 'laura.martinez@example.com', 'hashed_password_3', 'admin'),
('Carlos Sánchez', 'carlos.sanchez@example.com', 'hashed_password_4', 'user'),
('Marta López', 'marta.lopez@example.com', 'hashed_password_5', 'user');

INSERT INTO rooms (nombre, sede, capacidad, recursos) VALUES
('Sala A', 'Centro', 10, '["Proyector", "WiFi"]'),
('Sala B', 'Centro', 5, '["Pizarra", "WiFi"]'),
('Sala C', 'Sucursal Norte', 8, '["Pantalla", "Aire acondicionado"]'),
('Sala D', 'Sucursal Sur', 12, '["Proyector", "Videoconferencia"]'),
('Sala E', 'Centro', 20, '["WiFi", "Pizarra", "Pantalla"]');



INSERT INTO reservations (usuario_id, sala_id, fecha, hora_inicio, hora_fin, estado) VALUES
(1, 1, '2025-08-25', '09:00:00', '11:00:00', 'confirmada'),
(2, 2, '2025-08-25', '10:00:00', '12:00:00', 'confirmada'),
(3, 3, '2025-08-26', '14:00:00', '16:00:00', 'pendiente'),
(4, 1, '2025-08-26', '11:00:00', '13:00:00', 'confirmada'),
(5, 4, '2025-08-27', '08:00:00', '10:00:00', 'cancelada');

INSERT INTO penalties (user_id, fecha, motivo) VALUES
(1, '2025-07-10', 'Cancelación sin aviso'),
(2, '2025-08-05', 'Uso indebido de la sala'),
(3, '2025-08-15', 'Llegada tarde reiterada'),
(4, '2025-07-20', 'No respetó el horario de la reserva'),
(5, '2025-08-18', 'Cancelación frecuente');

