# 3012 ou 3001 Berne ? Une visite et une enveloppe aux Archives

Vous préparez une visite aux Archives de l’État de Berne. Une collègue doit leur écrire. Vos deux documents indiquent « Falkenplatz 4 », avec des codes postaux différents. Avant de corriger l’annuaire, regardez à quel endroit de la page des Archives chaque adresse apparaît. [Page « Adresse » des Archives de l’État](https://www.staatsarchiv.sta.be.ch/fr/start/ueber-uns/standort.html)

| Pour préparer… | Où lire sur la page | Adresse publiée |
| --- | --- | --- |
| La fiche de visite | Le paragraphe qui situe le bâtiment près de la gare | Falkenplatz 4, 3012 Berne |
| L’enveloppe | Le bloc « Contact » | Archives de l’État · Falkenplatz 4 · Case postale · 3001 Berne |

Les points médians du tableau marquent les changements de ligne sur l’enveloppe. « Case postale » figure juste avant « 3001 Berne ». La Poste indique cette place pour la mention de case postale. Le numéro postal d’acheminement (NPA) et la localité occupent la dernière ligne. [Guide d’adressage de La Poste](https://www.post.ch/fr/expedier-des-lettres/adressage-et-presentation/adressage-correct-des-envois)

## Deux lignes à importer

Imaginez qu’un annuaire reprenne ces deux adresses. Son import regroupe les lignes par institution et par rue, puis conserve la dernière adresse du groupe. Essayez de prévoir le résultat dans chaque ordre. Si vous ne contrôlez que l’enveloppe, dans quel ordre l’erreur vous échappe-t-elle ?

| Ordre d’import | NPA sur la fiche de visite | NPA sur l’enveloppe |
| --- | --- | --- |
| Visite, puis courrier | 3001 ✗ | 3001 ✓ |
| Courrier, puis visite | 3012 ✓ | 3012 ✗ |

Les deux NPA existent dans la source. Vérifier que le numéro a quatre chiffres ou qu’il apparaît sur la page laisserait passer les deux erreurs. L’import fictif a perdu **l’usage de l’adresse**. Dans le second ordre, l’enveloppe perd aussi la ligne « Case postale ».

## Une recette pour l’équipe qui reprend un annuaire

1. Conservez deux adresses pour cette institution et indiquez, sur chacune, son usage. Générez la fiche de visite et l’étiquette de l’enveloppe.
2. Inversez les lignes du fichier source et recommencez. Les deux sorties doivent rester identiques à celles du premier essai. Comparez chaque sortie à sa propre ligne du tableau des Archives, y compris la mention de case postale pour le courrier.
3. Dans une copie de test, retirez l’adresse de courrier. La fiche de visite doit toujours afficher 3012 Berne. Pour cet exercice, l’équipe a choisi de suspendre l’étiquette et d’afficher « Adresse de courrier à confirmer » jusqu’à vérification.

Le [petit programme Python](adresses.py) reproduit les deux erreurs, puis vérifie les trois essais. Enregistrez-le et lancez `python3 adresses.py`. Les résultats sont simulés sur votre ordinateur. L’annuaire et son défaut sont fictifs.

Exercice préparé par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. L’article du studio sur les cas d’erreur explique pourquoi décider à l’avance de ce que l’écran doit afficher quand une donnée manque. [Article de Vaynerov Technologies](https://vaynerov.com/fr/articles/scope-the-unhappy-path)
