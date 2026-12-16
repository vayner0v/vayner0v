-- Campione del cambio d'orario del 13 dicembre 2026.
-- Tutte le corse qui riportate partono da Lugano Autosilo Balestra.
-- Le sigle precedenti rimandano alle nuove linee per le destinazioni documentate.
WITH
rinvii(sigla_precedente, linea) AS (
    VALUES ('NE1', '443'), ('NE2', '436')
),
corse(linea, destinazione, notte, partenza, arrivo) AS (
    VALUES
        ('443', 'Tesserete Stazione', 'ven-sab', '01:02', '01:48'),
        ('443', 'Tesserete Stazione', 'sab-dom', '01:08', '01:54'),
        ('436', 'Agra Roncone',       'ven-sab', '01:05', '01:31'),
        ('436', 'Agra Roncone',       'sab-dom', '01:10', '01:36')
),
ricerche(prova, sigla, destinazione, notte) AS (
    VALUES
        (1, 'NE1', 'Tesserete Stazione', 'ven-sab'),
        (2, 'NE1', 'Tesserete Stazione', 'sab-dom'),
        (3, 'NE2', 'Agra Roncone',       'ven-sab'),
        (4, 'NE2', 'Agra Roncone',       'sab-dom'),
        (5, 'NE1', 'Porza',              'ven-sab')
)
SELECT r.prova, r.sigla, r.destinazione, r.notte,
       c.linea, c.partenza, c.arrivo,
       CASE WHEN c.linea IS NULL THEN 'Verificare la singola corsa'
            ELSE 'Corsa documentata' END AS esito
FROM ricerche AS r
LEFT JOIN rinvii AS m ON m.sigla_precedente = r.sigla
LEFT JOIN corse AS c ON c.linea = m.linea
                    AND c.destinazione = r.destinazione
                    AND c.notte = r.notte
ORDER BY r.prova;
