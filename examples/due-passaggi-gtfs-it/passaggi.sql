-- Due corse programmate in una sola giornata. Tutti i dati sono inventati.
-- Esercizio dell’assistente IA di Edward Amirain per Vaynerov Technologies.
WITH orario(trip_id, stop_sequence, stop_id, departure_time) AS (
    VALUES
        ('GIRO',    10, 'PIAZZA', '08:00:00'),
        ('GIRO',    30, 'MUSEO',  '08:14:00'),
        ('GIRO',    50, 'PIAZZA', '08:32:00'),
        ('DIRETTA', 50, 'FIERA',  '08:45:00')
),
aggiornamento(trip_id, stop_sequence, stop_id, delay_seconds) AS (
    -- Cambia 50 in 10 solo qui per provare il primo passaggio.
    VALUES ('GIRO', 50, 'PIAZZA', 150)
)
SELECT
    o.trip_id,
    o.stop_sequence,
    o.stop_id,
    o.departure_time AS orario,
    (o.trip_id = a.trip_id AND o.stop_id = a.stop_id) AS corsa_e_fermata,
    (o.stop_sequence = a.stop_sequence) AS solo_sequenza,
    CASE WHEN o.trip_id = a.trip_id AND o.stop_sequence = a.stop_sequence
         THEN time(o.departure_time, printf('%+d seconds', a.delay_seconds))
    END AS previsione_diretta
FROM orario AS o
CROSS JOIN aggiornamento AS a
ORDER BY o.departure_time;
