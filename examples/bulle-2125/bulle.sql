-- SQLite. Données communales / Gemeindedaten: Service de la statistique et de la
-- donnée, Fribourg. Extrait adapté / bearbeiteter Auszug, CC BY-SA 4.0.
-- https://opendata.fr.ch/explore/assets/reference_communes_ogd/
-- https://creativecommons.org/licenses/by-sa/4.0/
-- Dates ISO. « NA » est représenté par NULL dans la colonne fin (Gültigkeitsende).
CREATE TABLE commune (
    hist TEXT PRIMARY KEY,
    code TEXT NOT NULL,
    nom TEXT NOT NULL,
    debut TEXT NOT NULL,
    fin TEXT,
    code_actuel TEXT NOT NULL,
    hist_actuel TEXT NOT NULL
);

INSERT INTO commune VALUES
    ('11462', '2125', 'Bulle',           '1848-09-12', '2005-12-31', '2125', '14528'),
    ('12587', '2154', 'La Tour-de-Trême', '1848-09-12', '2005-12-31', '2125', '14528'),
    ('14528', '2125', 'Bulle',           '2006-01-01', NULL,         '2125', '14528');

-- Trois fiches fictives / drei erfundene Archivkarten.
CREATE TABLE fiche (id TEXT PRIMARY KEY, jour TEXT NOT NULL, code TEXT NOT NULL);
INSERT INTO fiche VALUES
    ('A', '2005-12-31', '2125'),
    ('B', '2005-12-31', '2154'),
    ('C', '2006-01-01', '2125');

-- 1. Nombre de candidats par fiche, avec le code seul.
--    Wie viele Treffer liefert allein die Gemeindenummer?
SELECT f.id, COUNT(c.hist) AS candidats
FROM fiche AS f
LEFT JOIN commune AS c ON c.code = f.code
GROUP BY f.id
ORDER BY f.id;

-- 2. Contrôle supplémentaire / zusätzlicher Prüffall.
INSERT INTO fiche VALUES ('D', '2006-01-01', '2154');

-- 3. État à la date de la fiche / Gemeindestand am Datum der Karte.
--    Conserver les fiches sans correspondance / auch Karten ohne Treffer zeigen.
SELECT f.id, f.jour, f.code, c.nom, c.hist, c.code_actuel, c.hist_actuel
FROM fiche AS f
LEFT JOIN commune AS c
  ON c.code = f.code
 AND c.debut <= f.jour
 AND (c.fin IS NULL OR f.jour <= c.fin)
ORDER BY f.id;
