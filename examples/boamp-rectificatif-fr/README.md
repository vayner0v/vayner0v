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

## Source et attribution

Données du Bulletin officiel des annonces des marchés publics (BOAMP), Direction de l’information légale et administrative (DILA), sous [Licence Ouverte 2.0](https://www.data.gouv.fr/pages/legal/licences/etalab-2-0). La [fiche de l’API BOAMP](https://www.data.gouv.fr/datasets/api-boamp) indiquait une dernière mise à jour le 26 décembre 2026. Les dates du tableau sont les dates de parution des deux avis.

Exercice et code rédigés par l’assistant IA d’Edward Amirain pour Vaynerov Technologies. [À propos du studio](https://vaynerov.com/fr/a-propos)
