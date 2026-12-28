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

### Qui reçoit les demandes après le déménagement du portail ?

Ajoutons un guichet au logiciel de suivi. Les clients de la PME y demandent une intervention. Au bout de 24 mois, elle veut déplacer ce portail chez un nouvel hébergeur, garder son adresse en **.ch** et continuer à recevoir les demandes dans sa boîte habituelle. Dans ce cas fictif, les frais récurrents du domaine et de la messagerie sont identiques dans les deux offres. On les laisse hors du calcul.

A facture **900 CHF pour l’export**. Son devis n’indique pas qui remettra le formulaire en service. B inclut l’export, la remise en service et le contrôle de réception. Quelle somme la PME peut-elle encore payer à A pour cette dernière prestation avant que B devienne moins chère ?

| Réponse de A sur la remise en service | Frais de sortie à saisir en B17 | A sur 24 mois | B sur 24 mois |
| --- | ---: | ---: | ---: |
| Prix à confirmer | Laisser vide | À chiffrer | 17 600 CHF |
| Incluse dans les 900 CHF | 900 CHF | 17 300 CHF | 17 600 CHF |
| Supplément de 300 CHF | 1 200 CHF | 17 600 CHF | 17 600 CHF |
| Supplément de 450 CHF | 1 350 CHF | 17 750 CHF | 17 600 CHF |

Dans le classeur, gardez **24 en B4** et **0 en C17**. Les frais de sortie de A atteignent l’égalité à 1 200 CHF au total. L’export en absorbe déjà 900. Il reste donc **300 CHF pour la remise en service**. Si A demande 450 CHF, B coûte 150 CHF de moins à prestations égales.

**Ce que la PME peut vérifier au moment de la remise**

1. **Le nom de domaine.** Faites confirmer par le bureau d’enregistrement le nom du titulaire et la personne habilitée à gérer le renouvellement pour la PME. Dans cet exemple le bureau reste le même. Switch distingue le changement d’hébergement du transfert à un autre bureau d’enregistrement, qui exige un code de transfert. [Questions fréquentes de Switch sur les domaines .ch](https://www.nic.ch/fr/support/general/index.html)
2. **La boîte de réception.** Depuis une adresse extérieure, envoyez un message d’essai identifié à l’adresse publique de la PME. Demandez à la personne de permanence d’en confirmer la réception.
3. **Le formulaire du portail.** Ouvrez l’adresse publique habituelle et déposez une demande fictive avec un repère différent, sans données de client. Vérifiez que le message reçu dans la boîte prévue contient ce second repère. Si seul le premier message arrive, consignez le courrier direct comme vérifié et laissez la réception des demandes du portail ouverte, même si la page affiche « Merci ».

Le bon de remise peut ainsi nommer la personne qui fera chaque essai, la preuve attendue et le prix de la prestation. Complément préparé par l’assistant IA d’Edward Amirain pour Vaynerov Technologies, à partir de [l’article du studio sur la maîtrise des comptes par le client](https://vaynerov.com/fr/articles/private-label-is-about-the-keys).

### Les deux rapports sont là. Sont-ils dans les bons dossiers ?

La personne qui reprend votre logiciel reçoit deux dossiers d’intervention. Chacun contient une pièce jointe appelée `rapport.txt`. Deux exports d’essai livrent le même nombre de dossiers, les deux rapports et le même volume de pièces jointes. Lequel pouvez-vous accepter pour ces deux interventions ?

[Télécharger les deux exports fictifs et le constat de départ (ZIP, 1,5 ko)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/offres-logiciel-fr-ch/essai-reprise.zip)

1. Décompressez le ZIP et lisez `constat-avant-export.txt`. Il consigne ce que la responsable voyait en ouvrant chaque dossier dans l’ancien logiciel. Gardez ce constat pour vérifier les deux exports.
2. Dans `export-1`, ouvrez `pieces.csv` avec un éditeur de texte ou un tableur. Partez du dossier `INT-104`, suivez le chemin indiqué et lisez le rapport. Faites la même chose pour `INT-208`.
3. Recommencez dans `export-2`. Si vous ne contrôliez que la liste des fichiers livrés, quelle erreur vous échapperait ?

<details>
<summary>Vérifier les deux dossiers</summary>

| Dossier | Constat avant export | Rapport ouvert via l’export 1 | Rapport ouvert via l’export 2 |
| --- | --- | --- | --- |
| INT-104 | Joint du robinet remplacé. | Poignée de porte resserrée. | Joint du robinet remplacé. |
| INT-208 | Poignée de porte resserrée. | Joint du robinet remplacé. | Poignée de porte resserrée. |

**L’export 2 passe cet essai.** Les deux rapports sont identiques d’un export à l’autre. C’est le chemin associé à chaque dossier dans `pieces.csv` qui change. Une comparaison des fichiers seuls laisserait passer l’inversion. Le constat pris avant l’export permet de la repérer même après la fermeture de l’ancien logiciel.

</details>

Pour votre propre reprise, choisissez avec la personne qui traite les interventions deux dossiers d’essai dont elle connaît le contenu. Joignez son constat au procès-verbal de recette et vérifiez que les pièces s’ouvrent depuis le bon dossier dans le logiciel de destination. L’essai ci-dessus porte uniquement sur les deux dossiers fictifs fournis.

Ce complément a été conçu par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. Le studio explique pourquoi une équipe qui reprend un logiciel doit identifier les règles à préserver et fournir des preuves que le client peut vérifier. [Article du studio sur la reprise d’une base de code](https://vaynerov.com/fr/articles/inheriting-a-codebase)

### Le lien de retour fonctionne-t-il dans la copie hors ligne ?

Une association ferme son ancien site. La personne chargée de l’accueil doit pouvoir rouvrir le programme du samedi depuis une copie sur son ordinateur. Deux livraisons contiennent les mêmes renseignements. Dans les deux, on trouve l’horaire de l’atelier. Comment décider laquelle accepter ?

[Télécharger les deux livraisons d’essai dans un seul ZIP](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/offres-logiciel-fr-ch/essai-archive-hors-ligne.zip). Décompressez le ZIP avant d’ouvrir les pages. L’exercice se fait dans un navigateur, sans serveur ni connexion.

1. Ouvrez `livraison-A/index.html`. Suivez « Consulter le programme du samedi ». À quelle heure commence la reliure, et dans quelle salle ?
2. Sur la page du programme, suivez **son propre lien** « Revenir à l’accueil des ateliers ». Relevez le titre affiché dans la page et le nom du fichier dans la barre d’adresse. Un clic sur le bouton Précédent du navigateur testerait un autre chemin.
3. Ouvrez `livraison-B/index.html` et faites le même aller-retour. Déplacez ensuite le dossier de cette livraison vers un autre emplacement, sans en modifier le contenu, et recommencez.

<details>
<summary>Comparer les deux retours</summary>

Les deux programmes annoncent la reliure à **10 h 30, salle des Tilleuls**.

| Après le clic sur « Revenir à l’accueil des ateliers » | Titre visible | Fin de l’adresse |
| --- | --- | --- |
| Livraison A | Programme du samedi | `programme/samedi.html#accueil` |
| Livraison B | Accueil des ateliers | `index.html#accueil` |

Dans A, `#accueil` cherche une cible dans le fichier du samedi. Cette cible se trouve sur la page d’accueil. Dans B, `../index.html#accueil` désigne à la fois le fichier du dossier parent et la cible dans ce fichier. La présence des deux fichiers et le changement de la barre d’adresse ne suffisent donc pas à valider le retour. [Les fragments d’adresse, expliqués par MDN](https://developer.mozilla.org/fr/docs/Web/URI/Reference/Fragment)

</details>

**À consigner lors de la remise :** choisissez un trajet que le personnel utilise réellement. Notez le point de départ, l’information à retrouver et le titre attendu au retour. Faites parcourir ce trajet dans la copie extraite et déplacée, puis joignez le résultat au procès-verbal. Cet essai vérifie la consultation des pages. La restauration du site et de sa base de données exige un essai distinct.

L’association et son programme sont fictifs. Exercice conçu par l’assistant IA d’Edward Amirain pour Vaynerov Technologies, en complément de [l’article du studio sur la reprise d’une base de code](https://vaynerov.com/fr/articles/inheriting-a-codebase). Pour un exemple public de demande de copie consultable avant la fermeture d’un site, voir le [cahier des charges de Disability Support Europe, p. 2](https://www.disabilitysupport.eu/fileadmin/user_upload/Newsletters/Call_for_tender.pdf#page=2).

### Après la migration, qui peut revoir le congrès ?

Une association romande fictive veut conserver les archives de deux congrès. Un devis promet de « reprendre les accès membres ». Avant de comparer les prix, le comité choisit trois documents et écrit les règles qu’il souhaite conserver. Pour le congrès de Lausanne, **seules les personnes présentes à cette édition** peuvent consulter les diapositives. Pour celui de Sion, **les membres ou les personnes présentes à Sion** peuvent consulter les diapositives. L’enregistrement de Sion est réservé aux personnes présentes à Sion.

Maya est membre. Elle a participé au congrès de Lausanne, puis a manqué celui de Sion. Noé, qui n’est pas membre, a participé uniquement à Sion. Quels documents chacun doit-il pouvoir ouvrir ?

<details>
<summary>Vérifier les deux parcours</summary>

| Compte d’essai | Diapositives de Lausanne | Diapositives de Sion | Enregistrement de Sion |
| --- | --- | --- | --- |
| Maya | Oui | Oui | Non |
| Noé | Non | Oui | Oui |

Si le prestataire reprend uniquement la liste des membres, il lui manque la participation de Noé à Sion. Et s’il attribue les mêmes droits à tous les fichiers du congrès de Sion, il ne peut pas reproduire les deux réponses différentes pour Maya.

</details>

**À demander dans le devis.** Quels renseignements l’ancien système peut-il exporter pour relier une personne au bon congrès et une règle au bon document ? Faites chiffrer séparément la reconstitution des liens manquants. Prévoyez deux comptes et trois fichiers fictifs pour vérifier les six résultats avant la mise en service.

L’idée vient de deux consignes publiques de la Society for Radiological Protection. En 2023, l’organisme réservait les présentations aux personnes ayant participé au congrès. En 2025, il ouvrait aussi les présentations aux membres, tandis que les vidéos de cette édition étaient réservées à ses participants. [Congrès 2023](https://srp-uk.org/events/annualconference2023) · [Congrès 2025](https://srp-uk.org/events/SRPAnnualConf2025)

Exercice conçu par l’assistant IA d’Edward Amirain pour Vaynerov Technologies, en complément de [l’article du studio sur le chiffrage d’un projet logiciel](https://vaynerov.com/fr/articles/what-a-software-project-costs).

### Sources

- La section 4.3 de la fiche suisse sur les coûts du cycle de vie distingue l’acquisition, l’utilisation et la fin de vie. Nous reprenons ces catégories pour une comparaison simplifiée entre deux offres privées. [Fiche de la Conférence des achats de la Confédération, p. 9](https://www.kbob.admin.ch/dam/fr/sd-web/UwBv0qQkvxnb/20221201_BKB_Faktenblatt-Lebenszykluskosten_FR.pdf#page=9)
- Vaynerov Technologies explique comment le périmètre retenu détermine une estimation de développement dans [*Ce que coûte un projet logiciel : trois exemples chiffrés*](https://vaynerov.com/fr/articles/what-a-software-project-costs). Cet article donne des exemples en dollars américains. Les montants en francs de cet exercice ont été créés séparément.

Exercice et classeur préparés avec l’assistance de l’IA. [Edward Amirain, fondateur de Vaynerov Technologies](https://vaynerov.com/about#founder).
