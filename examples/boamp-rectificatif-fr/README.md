# Retrouver le rectificatif d’un avis du BOAMP

Comment savoir si la date limite d’un marché a changé ? Cet exemple suit la consultation MAR26-23 de France Éducation international, qui porte sur la maintenance de deux sites Drupal. Une recherche limitée au champ `datelimitereponse` de l’avis initial ferait programmer une alerte neuf jours trop tôt.

## Reproduire la vérification

Enregistrez le [script Python](verifier_avis.py), puis exécutez cette commande dans son dossier avec une connexion internet. Le script interroge l’API publique du BOAMP et ne nécessite aucune dépendance externe.

```sh
python3 verifier_avis.py 26-116592
```

Le script recherche l’identifiant de l’avis initial dans `idweb` et dans `annonce_lie`, puis affiche les résultats par date de parution. Pour relire une réponse JSON complète de la même requête, ajoutez `--fichier chemin/vers/reponse.json`.

## Lire le résultat

| Parution | Source | Ce qu’on y lit |
| --- | --- | --- |
| 2 décembre 2026 | [Avis initial 26-116592](https://www.boamp.fr/pages/avis/?q=idweb:26-116592) | L’avis annonce une remise des offres le 11 janvier 2027 à midi. |
| 22 décembre 2026 | [Rectificatif 26-123907](https://www.boamp.fr/pages/avis/?q=idweb:26-123907) | Le champ `datelimitereponse` vaut `null`. Le texte de `FNSimple.rectificatif.infosRectif` reporte la remise au 20 janvier 2027 à midi. |

Le [profil d’acheteur sur PLACE](https://www.marches-publics.gouv.fr/entreprise/consultation/3111392?orgAcronyme=f2h) donne le fuseau de l’échéance révisée. Au moment de la vérification, le 27 décembre 2026 à 5 h 10 à Paris, il indiquait **le mercredi 20 janvier 2027 à 12 h à Paris, soit 6 h à New York**.

Dans la réponse de l’API, le champ `donnees` contient du JSON sous forme de texte. Le script le décode pour lire le rectificatif, même quand sa date structurée est vide.

Le script part d’un avis initial au format `FNSimple` et lit uniquement les avis qui le référencent directement. Un avis lié peut modifier une autre clause du marché. Lisez le texte de chaque modification, puis vérifiez la date et le fuseau sur le profil d’acheteur avant de programmer une alerte.

## Quand faut-il poser sa question ?

Une équipe prévoit de demander une précision à France Éducation international le lundi 11 janvier 2027. Son calendrier affiche bien le 20 janvier pour le dépôt des offres. A-t-elle prévu sa question assez tôt ?

Le [règlement de la consultation, section VIII.1, page 16 (PDF)](https://www.marches-publics.gouv.fr/index.php?page=Entreprise.EntrepriseDownloadReglement&id=MzExMTM5Mg==&orgAcronyme=f2h#page=16) demande aux candidats de poser leurs questions par écrit sur PLACE au plus tard dix jours calendaires avant la remise des offres. Il précise que ces délais sont recalculés si la remise est reportée.

En remontant de dix jours à partir du **mercredi 20 janvier**, on arrive au **dimanche 10 janvier**. Le lundi 11 est déjà à neuf jours du dépôt. Pour organiser le travail de l’équipe, programmez un rappel avant le week-end. La clause ne donne pas d’heure distincte pour les questions.

Gardez un second repère pour relire les réponses. Si une précision est nécessaire pour préparer l’offre, l’acheteur prévoit de publier une réponse commune sur PLACE au plus tard six jours calendaires avant le dépôt. Ici, ce calcul donne le **jeudi 14 janvier**. Dans le calendrier de l’équipe, indiquez « consulter PLACE » pour ce jour-là. La publication effective d’une réponse reste à vérifier.

## Quand le marché est annulé

Deux avis peuvent avoir le même champ `datelimitereponse` vide et appeler des décisions différentes. Le rectificatif ci-dessus reporte le dépôt des offres. Un avis d’annulation peut mettre fin à la consultation. Le script affiche alors le texte de `FNSimple.annulation.infosAnnulation`. Lisez-le pour savoir quels lots sont concernés.

| Commande | Ce que l’acheteur a publié |
| --- | --- |
| `python3 verifier_avis.py 26-118960` | Pour la formation de commis de cuisine, la remise des offres était prévue le 11 janvier. L’[avis du 21 décembre (PDF)](https://www.boamp.fr/telechargements/FILES/PDF/2026/12/26-123254.pdf) annule la consultation et donne pour motif « Disparition du besoin ». |
| `python3 verifier_avis.py 26-118973` | Pour la maintenance d’équipements en Provence Verte, la date initiale était le 20 janvier. L’[avis du 22 décembre (PDF)](https://www.boamp.fr/telechargements/FILES/PDF/2026/12/26-124171.pdf) déclare sans suite les lots 1 et 2. Ce sont les deux lots de cette consultation. |

Dans ces deux cas, l’annulation couvre toute la consultation. Voici un cas où elle ne vise qu’un lot. Exécutez `python3 verifier_avis.py 26-14660`. L’[avis initial du 11 février (PDF)](https://www.boamp.fr/telechargements/FILES/PDF/2026/02/26-14660.pdf) détaille quatre lots pour la collecte des biodéchets. L’[avis du 31 mars (PDF)](https://www.boamp.fr/telechargements/FILES/PDF/2026/03/26-32914.pdf) déclare sans suite le seul lot 2, qui porte sur le logiciel et les dispositifs de contrôle d’accès. Cet avis ne donne pas le résultat des lots 1, 3 et 4.

Dans un tableau de suivi, associez la décision au numéro du lot quand l’acheteur en précise un. Gardez le lien vers l’avis qui justifie le changement.

## Que devient le lot 2 après mars ?

Pour suivre les abri-bacs du Centre Corse, partez du SIRET de l’acheteur (`24202007100047`), puis comparez l’objet et la référence de chaque marché. Le BOAMP donne la décision de mars. Les [données essentielles de la commande publique pour cet acheteur en 2026 (JSON)](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?where=acheteur_id%3D%2724202007100047%27+AND+datenotification+%3E%3D+date%272026-01-01%27+AND+datenotification+%3C+date%272027-01-01%27&select=id%2Cobjet%2Cdatenotification%2Cdatepublicationdonnees%2Cmontant%2Ctitulaire_id_1&limit=100) apportent deux résultats pour les biodéchets.

| Fourniture | Référence déclarée par l’acheteur | Titulaire | Montant déclaré HT |
| --- | --- | --- | ---: |
| Lot 1 · Abris pour les bacs | `2026-03 LOT1` | Corse Collectivités | 54 950 € |
| Lot 2 · Logiciel et dispositifs de contrôle d’accès | `2026-03 bis` | Balagne Réparation Électromécanique | 53 390 € |

Les deux marchés portent la même date de notification, le **5 juin 2026**. Le **5 novembre** est la date de publication de leurs données. Le SIRET de chaque titulaire permet de retrouver son nom dans l’annuaire public ([lot 1](https://recherche-entreprises.api.gouv.fr/search?q=85087145000019&per_page=1), [lot 2](https://recherche-entreprises.api.gouv.fr/search?q=91067774900012&per_page=1)).

Dans votre suivi du lot 2, conservez la décision « sans suite » de mars sous la référence initiale `2026-03`. Ajoutez une ligne pour le marché notifié en juin sous la référence `2026-03 bis`. Une recherche limitée à la référence exacte de février manquerait cette seconde ligne. Pour les lots 3 et 4, le résultat reste à vérifier. La recherche par acheteur et année, consultée le 31 décembre 2026, ne livre aucune ligne identifiable pour ces deux lots.

Les montants et dates de notification proviennent des [données essentielles de la commande publique publiées par la Direction des affaires juridiques](https://data.economie.gouv.fr/explore/dataset/decp-2022-marches-valides/information/), sous Licence Ouverte 2.0. Le champ `montant` indique un forfait ou un maximum estimé hors taxes. Pour connaître les sommes effectivement payées, il faudrait une autre source.

## Quel code décrit l’achat du Centre Corse ?

Une équipe cherche dans ses achats de 2026 le logiciel de contrôle d’accès aux abri-bacs. Dans le marché `2026-03 bis`, c’est le champ `objet` qui nomme le logiciel et les dispositifs de contrôle d’accès. Le champ `codecpv` classe l’achat. Si l’équipe enrichit ensuite son tableau avec le SIRET du titulaire, elle obtient aussi son code APE, qui décrit l’activité principale de l’établissement. [Définition du CPV par la Commission européenne](https://single-market-economy.ec.europa.eu/single-market/public-procurement/digital-procurement/common-procurement-vocabulary_en)

Voici ce que renvoyaient les deux API le **1er janvier 2027** pour ces marchés. La colonne du ministère conserve le préfixe `INX` tel qu’il figure dans les données du lot 1.

| Référence du marché | `codecpv` du ministère | SIRET du titulaire | `activite_principale` | `activite_principale_naf25` |
| --- | --- | --- | --- | --- |
| `2026-03 LOT1` | `INX 28824000-4` | `85087145000019` | `46.69B` | `46.64J` |
| `2026-03 bis` | `30000000-9` | `91067774900012` | `33.14Z` | `33.14Y` |

Pour refaire la vérification, ouvrez [les deux lignes du ministère](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?where=acheteur_id%3D%2724202007100047%27+AND+%28id%3D%272026-03+LOT1%27+OR+id%3D%272026-03+bis%27%29&select=id%2Ccodecpv%2Cobjet%2Ctitulaire_id_1&limit=20), puis recherchez le SIRET de chaque titulaire dans l’API Recherche d’entreprises de la DINUM. Dans `matching_etablissements`, lisez les codes sur la ligne portant ce SIRET. Le [relevé du 1er janvier (CSV)](centre-corse-2027-01-01.csv) conserve l’objet intégral des deux marchés et les valeurs observées ce jour-là.

**Si vous réimportez le fichier en janvier**, datez les codes d’activité dans votre tableau. La NAF 2025 entre en vigueur le 1er janvier. Pour les entreprises actives, la DINUM prévoit le **6 janvier 2027** de renvoyer le nouveau code dans `activite_principale` et la valeur `null` dans `activite_principale_naf25`. Pour contrôler la transition, reprenez le SIRET du lot 2 et vérifiez dans quel champ apparaît `33.14Y`. Conservez à part l’objet et le CPV tirés de la déclaration de marché. [Calendrier publié par la DINUM](https://www.data.gouv.fr/dataservices/api-recherche-dentreprises)

## Retrouver un achat quand le code CPV change

Vous avez repéré les abri-bacs dans l’avis de février. Pour retrouver le montant attribué, vous cherchez les huit chiffres du code de cet avis dans les données des marchés notifiés en juin. Combien des deux marchés retrouvez-vous ?

| Fourniture | CPV dans l’avis initial du BOAMP | Champ `codecpv` dans les données du marché notifié |
| --- | --- | --- |
| Lot 1 · Abris pour les bacs | `44613800` | `INX 28824000-4` |
| Lot 2 · Logiciel et dispositifs de contrôle d’accès | `48621000` | `30000000-9` |

**Aucun des deux.** Même en comparant uniquement les huit chiffres de chaque code, les deux paires diffèrent. Pour reproduire le constat, relevez les codes des lots 1 et 2 à la page 2 de l’avis, puis comparez-les aux deux lignes du CSV. Pour poursuivre la recherche, partez du SIRET de l’acheteur, de l’objet de chaque lot et des références successives. [Avis initial du 11 février, section 5](https://www.boamp.fr/telechargements/FILES/PDF/2026/02/26-14660.pdf#page=2) · [Relevé des deux marchés notifiés le 5 juin](centre-corse-2027-01-01.csv)

Le préfixe `INX` mérite d’être conservé. Dans le traitement publié par le ministère pour le format 2022, le script cherche le code dans le CPV 2008 et tente de le normaliser. Si le résultat échoue encore au contrôle de format, le script ajoute `INX` devant la valeur d’origine. [Traitement du champ CPV, lignes 910 à 937](https://github.com/139bercy/decp-arr2022/blob/df472302388a2a570a05aabdcac2b6ca7d294be7/augmente/nettoyage.py#L910-L937)

En 2003, `28824000-4` désignait le « mobilier urbain ». La racine `28824000` est absente de la liste CPV 2008 publiée par TED. Dans votre tableau, gardez `44613800` dans la colonne de l’avis de février et la valeur avec son préfixe dans celle du marché notifié. On peut ainsi relire les deux sources sans attribuer à l’acheteur une correction qu’il n’a pas publiée dans ces documents. [Nomenclature de 2003, p. 68](https://eur-lex.europa.eu/legal-content/FR/TXT/PDF/?uri=CELEX%3A32003R2151#page=68) · [Liste CPV 2008 de TED](https://github.com/OP-TED/eForms-SDK/blob/b423e8b91762b37075ac117f404e2fcbaab5aa22/codelists/cpv.gc)

## Source et attribution

Données du Bulletin officiel des annonces des marchés publics (BOAMP), Direction de l’information légale et administrative (DILA), sous [Licence Ouverte 2.0](https://www.data.gouv.fr/pages/legal/licences/etalab-2-0). La [fiche de l’API BOAMP](https://www.data.gouv.fr/datasets/api-boamp) indiquait une dernière mise à jour le 26 décembre 2026. Les avis cités ont été consultés le 27 décembre 2026, heure de Paris.

Exercice et code rédigés par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. [À propos du studio](https://vaynerov.com/fr/a-propos)
