-- SQLite. Consulta de solo lectura con cinco fichas ficticias.
-- Cambia la fecha de corte o una fecha de comprobación y vuelve a ejecutarla.
WITH
politica(fecha_corte, dias_de_vigencia) AS (
    VALUES ('2026-12-04', 90)
),
fichas(nombre, estado, fecha_comprobacion, fecha_edicion) AS (
    VALUES
        ('Taller de currículum',  'active',             '2026-08-18', '2026-12-03T10:00:00.000Z'),
        ('Sala de ordenadores',  'active',             '2026-09-05', '2026-09-05T14:30:00.000Z'),
        ('Club de conversación', 'active',             NULL,         '2026-12-03T11:00:00.000Z'),
        ('Aula de idiomas',      'temporarily closed', '2026-12-01', '2026-12-02T12:00:00.000Z'),
        ('Punto de impresión',   'active',             '2026-12-05', '2026-12-03T13:00:00.000Z')
)
SELECT
    nombre,
    estado,
    fecha_comprobacion,
    fecha_edicion,
    CASE
        WHEN fecha_comprobacion IS NULL THEN 'Sin comprobación registrada'
        WHEN fecha_comprobacion > fecha_corte THEN 'Revisar fecha futura'
        WHEN fecha_comprobacion < date(fecha_corte, '-' || dias_de_vigencia || ' days')
            THEN 'Pedir confirmación'
        ELSE 'Dentro del plazo'
    END AS revision
FROM fichas CROSS JOIN politica
ORDER BY nombre;
