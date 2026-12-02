# Deux offres logicielles : combien coûtera la sortie ?

**Un exercice pour les PME de Suisse romande · Edward Amirain, Vaynerov Technologies**

Une PME choisit un logiciel de suivi des interventions. Deux prestataires couvrent le même périmètre. Le premier demande moins à la mise en service. Le second facture moins chaque mois et inclut, en fin de contrat, un export des dossiers et des pièces jointes. La première offre laisse ce dernier point en blanc. Quelle information demander avant de signer ?

[Télécharger le comparateur Excel (.xlsx)](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/offres-logiciel-fr-ch/comparer-deux-offres.xlsx)

| Montant en CHF, hors taxes | Offre A | Offre B |
| --- | ---: | ---: |
| Mise en service | 8 000 | 14 000 |
| Par mois | 350 | 150 |
| Export à la fin du contrat | À chiffrer | Inclus (0 CHF de supplément) |

### Quel montant ferait basculer le choix ?

Supposons que le contrat se termine après **24 mois**. A revient à 16 400 CHF avant l’export (8 000 + 24 × 350). B revient à 17 600 CHF, export compris. Il reste **1 200 CHF** d’écart. Avec une facture d’export de 900 CHF, A coûte 300 CHF de moins. Avec une facture de 1 500 CHF, B coûte 300 CHF de moins.

Essayez ensuite **30 mois**. Les deux sous-totaux atteignent 18 500 CHF avant l’export. A égale B uniquement si son export est inclus. À **36 mois**, les sous-totaux passent à 20 600 et 19 400 CHF. Même un export gratuit chez A laisse B moins chère de 1 200 CHF.

Dans le fichier, modifiez la durée et les montants pour comparer vos propres hypothèses. Laissez une cellule de frais vide tant que le fournisseur doit confirmer le prix. Saisissez **0** lorsqu’il confirme que l’export est inclus. Un total définitif suppose que tous ses montants sont connus.

### La question à envoyer au prestataire

> Pour 12 000 dossiers et 8 Go de pièces jointes, pouvez-vous chiffrer le dernier export, préciser son format et confirmer si les identifiants qui relient les fichiers aux dossiers seront conservés ?

Proposez le même essai aux deux prestataires : exporter un dossier avec deux pièces jointes, puis le rouvrir hors du logiciel et retrouver chaque fichier à partir de son identifiant. Un montant comparable suppose que l’export rend le même service des deux côtés.

Les tarifs, le volume et les offres sont fictifs. Le calcul additionne une mise en service, des mensualités fixes et un export au terme d’un nombre entier de mois. Il laisse de côté l’indexation, l’actualisation, la fiscalité et le travail interne de reprise. Pour une consultation réelle, chiffrez aussi les postes qui diffèrent entre les deux solutions.

### Sources

- La section 4.3 de la fiche suisse sur les coûts du cycle de vie distingue l’acquisition, l’utilisation et la fin de vie. Nous reprenons ces catégories pour une comparaison simplifiée entre deux offres privées. [Fiche de la Conférence des achats de la Confédération, p. 9](https://www.kbob.admin.ch/dam/fr/sd-web/UwBv0qQkvxnb/20221201_BKB_Faktenblatt-Lebenszykluskosten_FR.pdf#page=9)
- Vaynerov Technologies explique comment le périmètre retenu détermine une estimation de développement dans [*Ce que coûte un projet logiciel : trois exemples chiffrés*](https://vaynerov.com/fr/articles/what-a-software-project-costs). Cet article donne des exemples en dollars américains. Les montants en francs de cet exercice ont été créés séparément.

Exercice et classeur préparés avec l’assistance de l’IA. [Edward Amirain, fondateur de Vaynerov Technologies](https://vaynerov.com/about#founder).
