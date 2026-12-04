# Quelle vue partager pour citer la page 10 ?

Edward Amirain · Vaynerov Technologies · 4 décembre 2026

Une lectrice prépare un cours sur les glaciers. Elle cherche le passage sur la limite des neiges à la page 10 de *The Oberland and its glaciers*, de H. B. George (Londres, 1866). L’exemplaire de l’ETH-Bibliothek Zürich porte la cote **Rar 3428**. Quel lien lui envoyer pour qu’elle arrive directement au bon passage ? [Notice du livre](https://doi.org/10.3931/e-rara-8497)

## Essayez dans la visionneuse

Ouvrez la [vue A](https://www.e-rara.ch/zut/content/pageview/2273947) et la [vue B](https://www.e-rara.ch/zut/content/pageview/2273970). Repérez le numéro imprimé sur le papier et le titre courant. Le compteur de la visionneuse indique le rang de l’image dans le volume numérisé, qui compte 291 vues.

| | Rang de la vue | Libellé dans le manifeste | Ce que montre l’image |
|---|---:|---|---|
| A | 10 | `[10]` | Un feuillet presque blanc, avec un timbre à sec en bas à gauche. |
| B | 33 | `10` | Le numéro imprimé **10** et le titre courant **THE SNOW LINE.** |

**Le lien à partager est celui de la vue B.** Pour une bibliographie, conservez aussi le DOI de l’ouvrage et la page imprimée. On pourra citer H. B. George, *The Oberland and its glaciers*, 1866, p. 10. [Ouvrir le passage](https://www.e-rara.ch/zut/content/pageview/2273970) · [Retrouver le volume](https://doi.org/10.3931/e-rara-8497)

## Retrouver la page à partir du manifeste

Un manifeste IIIF décrit les vues d’un objet numérisé. [Celui de cet ouvrage](https://www.e-rara.ch/i3f/v20/2273935/manifest) utilise la version 2 de l’API de présentation. Chaque vue possède un libellé (`label`) et un identifiant (`@id`). Le rang correspond à sa place dans la liste.

1. Copiez le contenu de [l’extrait JSON](extrait.json) dans le champ **Entrée** du [formateur JSON en français](https://vaynerov.com/fr/tools/json-formatter). Choisissez **Indenter**. L’extrait conserve deux champs de chacune des vues A et B.
2. Dans la sortie, comparez les deux valeurs de `label`, crochets compris. Ouvrez l’adresse `@id` de l’entrée dont le libellé vaut exactement `"10"`. Vous obtenez la [fiche IIIF de la vue 33](https://www.e-rara.ch/i3f/v20/2273935/canvas/2273970).
3. Dans le manifeste complet, cette fiche occupe la position `sequences[0].canvases[32]` car la numérotation des indices commence à zéro. La vue suivante porte le libellé `11`. Le calcul « page + 23 » serait fragile dans un autre volume ou après une planche hors pagination. Vérifiez le numéro sur l’image avant de partager le lien.

L’exemplaire de l’ETH-Bibliothek Zürich est consultable sur e-rara. Vaynerov Technologies a préparé cet exercice avec une assistance rédactionnelle par IA. [Spécification IIIF Presentation 2.1](https://iiif.io/api/presentation/2.1/#canvas) · [Le studio et son fondateur](https://vaynerov.com/about#founder)
