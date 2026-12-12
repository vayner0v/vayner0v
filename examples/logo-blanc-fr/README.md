# Pourquoi le voilier blanc disparaît-il de l’affiche du club ?

Le club prépare deux affiches pour sa régate, l’une bleue, l’autre verte. On vous envoie un logo blanc sur fond transparent. Vous en faites un JPEG. Quand vous le posez sur l’affiche bleue, un carré blanc recouvre l’emplacement du bateau.

**Le choix se joue à l’export.** Dans le PNG d’origine, les pixels autour du voilier laissent voir le papier ou la couleur de l’affiche. Pour produire le JPEG, le convertisseur doit remplir ces pixels. Si vous choisissez du blanc, les voiles et le fond prennent la même couleur.

![Comparaison sur deux affiches, bleue et verte. Le PNG laisse voir la couleur de chaque affiche autour du voilier. Le JPEG sur blanc forme un carré blanc sur les deux. Le JPEG sur bleu se fond dans l’affiche bleue, mais laisse un carré bleu sur la verte.](comparaison.png)

## Essayez avec le même dessin

1. Téléchargez [le voilier blanc en PNG](voilier.png?raw=1). Glissez ce fichier dans le [convertisseur d’images en français](https://vaynerov.com/fr/tools/image-converter).
2. Choisissez **JPEG** et réglez la **Qualité** à 90 %. Sous **Arrière-plan**, choisissez le blanc (`#ffffff`). Utilisez **Télécharger** sur la ligne du fichier et nommez la copie `fond-blanc.jpg`.
3. Dans **Arrière-plan**, choisissez le bleu de l’affiche (`#16324f`). Le convertisseur repart du PNG déjà chargé. Téléchargez le nouveau résultat sous le nom `fond-bleu.jpg`.
4. Dans votre logiciel de mise en page, placez le PNG et les deux JPEG sur un rectangle bleu. Dupliquez la composition, puis passez le rectangle au vert (`#327160`). Regardez les coins des trois images. Lesquels prennent la couleur du nouveau fond ?

Les deux exports du convertisseur sont disponibles pour comparer vos résultats. [JPEG sur blanc](fond-blanc.jpg?raw=1) · [JPEG sur bleu](fond-bleu.jpg?raw=1)

**Quel fichier remettre au club ?** Gardez le PNG transparent pour les personnes qui réutiliseront le voilier sur d’autres supports. Si un site exige une affiche en JPEG, placez d’abord le PNG sur l’affiche terminée, puis exportez la page entière. Vous pourrez ainsi changer le fond de la prochaine affiche sans redessiner les voiles.

Le voilier a été dessiné pour cet exercice. Les deux JPEG proviennent du même PNG de 128 × 128 pixels. Dans la version exportée sur blanc, les 16 384 pixels sont blancs. Augmenter la qualité après coup ne permet plus d’en retrouver la silhouette. [Transparence dans la spécification PNG du W3C](https://www.w3.org/TR/png-3/#6AlphaRepresentation)

Exercice préparé et vérifié par l’assistant IA d’Edward Amirain pour [Vaynerov Technologies](https://vaynerov.com/fr/a-propos).
