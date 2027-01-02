# Deux comptes actifs par mois. Quelle offre de formation coûte le moins cher ?

Vous gérez les inscriptions aux formations d’une association en Suisse romande. Exactement deux comptes se connectent chaque mois, de janvier à décembre. Un fournisseur propose **6 CHF par compte actif dans le mois** (offre A). Un autre propose **30 CHF par compte actif dans l’année civile** (offre B). Avant de comparer les devis, il manque un renseignement. Est-ce que les mêmes comptes reviennent le mois suivant ?

## Suivez les comptes sur un an

Chaque cellule indique les deux comptes utilisés **chaque mois** du trimestre. Une seule connexion suffit pour être actif. Dix connexions du même compte dans la même période coûtent autant qu’une seule. Les dates suivent le calendrier local de l’association. Les deux offres sont fictives, sans minimum, paliers, prorata, taxes ni autres frais.

| Groupe | Janvier à mars | Avril à juin | Juillet à septembre | Octobre à décembre |
| --- | --- | --- | --- | --- |
| Fixe | F01 et F02 | F01 et F02 | F01 et F02 | F01 et F02 |
| Relais | R01 et R02 | R03 et R04 | R05 et R06 | R07 et R08 |

Pour l’offre A, comptez deux comptes chaque mois, puis additionnez les douze mois. Pour l’offre B, barrez chaque identifiant déjà rencontré depuis janvier. Quel devis choisiriez-vous pour chaque groupe ?

| Groupe | Somme des comptes actifs mensuels | Comptes distincts sur l’année | Offre A sur un an | Offre B sur un an |
| --- | ---: | ---: | ---: | ---: |
| Fixe | 24 | 2 | 144 CHF | **60 CHF** |
| Relais | 24 | 8 | **144 CHF** | 240 CHF |

L’association économise 84 CHF avec B pour le groupe Fixe. Pour le groupe Relais, elle économise 96 CHF avec A. Un tableau de bord qui affiche seulement « 2 actifs » chaque mois donnerait exactement les mêmes douze nombres pour les deux groupes.

## Vérifiez avec le journal des connexions

Dans le [journal fictif de 2027](connexions.csv), chaque ligne représente une connexion. En janvier, F01 apparaît le 3 et le 19, puis revient en février. Pour A, cela fait une unité en janvier et une autre en février. Pour B, F01 compte une seule fois sur toute l’année. Le journal couvre les douze mois. Avant de refaire le calcul sur un export réel, vérifiez la période couverte et la stabilité des identifiants.

Pour reproduire les deux totaux, enregistrez le CSV et le [calcul SQLite](comparer.sql) dans le même dossier. Depuis ce dossier, avec SQLite installé, exécutez la commande suivante.

```sh
sqlite3 :memory: < comparer.sql
```

**À demander au fournisseur.** « Un compte se connecte en janvier et en mars. Combien de fois figurera-t-il sur notre facture ? Que coûte un compte créé qui ne s’est jamais connecté ? À quelle date commence votre période de comptage ? » Le paiement annuel, à lui seul, ne répond à aucune de ces questions. Par exemple, TalentLMS distingue les comptes portant le statut actif dans ses offres standard et les comptes qui se sont connectés durant un cycle mensuel avec son option flexible. Les montants du tableau appartiennent à l’exercice. [Définitions du fournisseur](https://help.talentlms.com/hc/en-us/articles/9652402239516-How-TalentLMS-subscription-plans-work)

Exercice préparé par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. Il prolonge la méthode de l’atelier qui consiste à décrire le travail à accomplir avant de choisir un logiciel. [Configuration, intégration ou logiciel sur mesure ?](https://vaynerov.com/fr/articles/configuration-integration-or-custom)

Pour examiner le sort des dossiers de formation après la mise à jour d’un cours, utilisez le [kit de remplacement de modules SCORM](../remplacer-un-module-scorm/README.md).
