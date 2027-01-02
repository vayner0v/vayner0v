-- Depuis le dossier contenant connexions.csv : sqlite3 :memory: < comparer.sql
.bail on
.mode csv
.import connexions.csv connexions
.headers on
.mode column

WITH activite AS (
    SELECT cohorte, substr(date_locale, 1, 7) AS mois, compte
    FROM connexions
    WHERE date_locale >= '2027-01-01' AND date_locale < '2028-01-01'
),
par_mois AS (
    SELECT cohorte, mois, count(DISTINCT compte) AS comptes
    FROM activite
    GROUP BY cohorte, mois
),
facturation_mensuelle AS (
    SELECT cohorte, sum(comptes) AS unites_mensuelles
    FROM par_mois
    GROUP BY cohorte
),
facturation_annuelle AS (
    SELECT cohorte, count(DISTINCT compte) AS comptes_annuels
    FROM activite
    GROUP BY cohorte
)
SELECT cohorte, unites_mensuelles, comptes_annuels,
       6 * unites_mensuelles AS offre_A_CHF,
       30 * comptes_annuels AS offre_B_CHF
FROM facturation_mensuelle
JOIN facturation_annuelle USING (cohorte)
ORDER BY cohorte;
