DROP TABLE IF EXISTS historial_generacion;
DROP TABLE IF EXISTS informes;

CREATE TABLE informes (
    id SERIAL PRIMARY KEY,
    codigo_informe VARCHAR(30) NOT NULL UNIQUE,
    titulo VARCHAR(200) NOT NULL,
    fecha_emision DATE NOT NULL,
    area VARCHAR(100) NOT NULL,
    solicitante VARCHAR(120) NOT NULL,
    responsable VARCHAR(120) NOT NULL,
    estado VARCHAR(30) NOT NULL DEFAULT 'BORRADOR',
    creado_en TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE historial_generacion (
    id SERIAL PRIMARY KEY,
    informe_id INTEGER NOT NULL REFERENCES informes(id) ON DELETE CASCADE,
    generado_en TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    archivo_generado VARCHAR(255) NOT NULL
);

INSERT INTO informes (codigo_informe, titulo, fecha_emision, area, solicitante, responsable, estado) VALUES
('INF-2026-001', 'Diagnóstico de disponibilidad de servidores en sala de cómputo', '2026-11-10', 'Infraestructura y Redes', 'Dirección Académica', 'Kevin Gutiérrez', 'ACTIVO'),
('INF-2026-002', 'Revisión de tiempos de atención en mesa de ayuda técnica', '2026-11-12', 'Soporte TI', 'Coordinación Administrativa', 'Renso Choquepata', 'ACTIVO'),
('INF-2026-003', 'Control de inventario y estado de equipos periféricos', '2026-11-15', 'Logística y Soporte', 'Jefatura de Laboratorio', 'Edward Mamani', 'ACTIVO'),
('INF-2026-004', 'Evaluación de respaldos locales y pruebas de restauración', '2026-11-18', 'Seguridad y Continuidad', 'Subgerencia de Sistemas', 'Roger Mamani', 'ACTIVO'),
('INF-2026-005', 'Seguimiento de incidencias de conectividad en red interna', '2026-11-20', 'Redes y Comunicaciones', 'Coordinación de Operaciones', 'Kevin Gutiérrez', 'ACTIVO');

