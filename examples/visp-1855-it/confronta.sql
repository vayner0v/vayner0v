-- Terremoto di Stalden-Visp, 25 luglio 1855, ore 11:50 UTC.
-- Selezione didattica. Fonti e nomi originali delle località nel README.
-- NULL nel racconto: il sisma è menzionato come avvertito, senza grado.
WITH letture(localita, fonte, grado) AS (
    VALUES
        ('Ginevra', 'racconto IT', 'IV'),
        ('Zurigo',  'racconto IT', 'IV'),
        ('Genova',  'racconto IT', NULL),
        ('Ginevra', 'racconto FR', 'VI'),
        ('Zurigo',  'racconto FR', 'VI'),
        ('Genova',  'racconto FR', NULL),
        ('Ginevra', 'ECOS-09',    'V'),
        ('Zurigo',  'ECOS-09',    'VI')
),
confronto AS (
    SELECT
        localita,
        MAX(CASE WHEN fonte = 'ECOS-09' THEN grado END) AS riga_catalogo,
        COUNT(DISTINCT CASE WHEN fonte IN ('racconto IT', 'racconto FR')
                            THEN grado END) AS gradi_nei_racconti
    FROM letture
    GROUP BY localita
)
SELECT
    localita,
    riga_catalogo,
    CASE gradi_nei_racconti
        WHEN 0 THEN 'avvertito, grado non indicato'
        WHEN 1 THEN 'un solo grado riportato'
        ELSE 'gradi discordanti'
    END AS confronto_racconti
FROM confronto
ORDER BY localita;
