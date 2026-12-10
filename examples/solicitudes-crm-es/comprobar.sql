-- Prueba local. Las dos tablas y la vista existen solo durante esta sesión.
CREATE TEMP TABLE entregas (
    entrega INTEGER PRIMARY KEY,
    formulario TEXT NOT NULL,
    numero TEXT NOT NULL,
    correo TEXT NOT NULL,
    asunto TEXT NOT NULL
);

INSERT INTO entregas (entrega, formulario, numero, correo, asunto) VALUES
    (1, 'cotizacion', '017', 'prueba@example.invalid', 'Cotizar diez unidades'),
    (2, 'soporte',    '017', 'prueba@example.invalid', 'Cambiar una pieza'),
    (3, 'cotizacion', '017', 'prueba@example.invalid', 'Cotizar diez unidades');

CREATE TEMP TABLE destinos (
    formulario TEXT PRIMARY KEY,
    equipo TEXT NOT NULL
);
INSERT INTO destinos VALUES ('cotizacion', 'Ventas'), ('soporte', 'Soporte');

-- En este ejemplo, cada formulario lleva su propia numeración.
CREATE TEMP VIEW primeras_entregas AS
SELECT formulario, numero, MIN(entrega) AS primera
FROM entregas
GROUP BY formulario, numero;

SELECT
    COUNT(*) AS entregas_recibidas,
    COUNT(DISTINCT correo) AS contactos_del_ejemplo,
    COUNT(DISTINCT numero) AS numeros_sin_formulario,
    (SELECT COUNT(*) FROM primeras_entregas) AS solicitudes
FROM entregas;

SELECT e.formulario, e.numero, e.asunto, d.equipo,
       COUNT(*) AS veces_recibida
FROM primeras_entregas AS p
JOIN entregas AS e ON e.entrega = p.primera
JOIN entregas AS historial
  ON historial.formulario = p.formulario AND historial.numero = p.numero
LEFT JOIN destinos AS d ON d.formulario = e.formulario
GROUP BY e.entrega, e.formulario, e.numero, e.asunto, d.equipo
ORDER BY e.entrega;
