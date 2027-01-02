# La rubrique est en français. Et la phrase à lire ?

*Un exercice de l’assistant IA d’Edward Amirain pour Vaynerov Technologies · 2 janvier 2027*

Votre association publie le programme d’un atelier. La rubrique, les menus et le titre sont en français. La consigne d’entrée est déjà disponible en anglais, et sa traduction suivra. En attendant, les visiteurs doivent pouvoir repérer ce changement de langue. Un logiciel de lecture a aussi besoin de savoir dans quelle langue prononcer la consigne.

[Télécharger les trois aperçus à comparer (ZIP, utilisable hors ligne)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/traduction-en-attente-fr/apercus.zip)

1. Décompressez le fichier. Ouvrez **A.html**, puis **B.html** dans votre navigateur. Si la traduction automatique est activée, affichez l’original. Pour entrer dans la salle, quelle porte faut-il prendre ? Dans quelle langue l’avez-vous appris ? L’avis au-dessus de la consigne aide-t-il à le prévoir ?
2. Dans chaque aperçu, ouvrez **Afficher les langues déclarées**. Comparez la langue du document, celle de la phrase anglaise de l’avis et celle de la consigne. Les deux pages ont le même aspect. Quel réglage les distingue ?
3. Ouvrez **C.html**. La traduction vient de paraître. Vérifiez que le numéro de porte et l’orientation ont été conservés, puis cherchez l’avis de traduction. Devrait-il encore être là ?

| Aperçu | Ce que lit la personne | Langue déclarée pour la consigne |
| --- | --- | --- |
| A | Avis bilingue, puis consigne en anglais | `fr`, héritée de la page. Il manque une indication sur la consigne. |
| B | Même avis et même consigne | `en`, indiquée sur le paragraphe. |
| C | Consigne en français, sans avis d’attente | `fr`, héritée de la page. |

**Réponse pratique.** Dans les trois cas, il faut emprunter la porte 4, côté cour. En A et B, la phrase anglaise de l’avis a bien sa propre indication de langue. Celle-ci prend fin avec la phrase et ne s’étend pas au paragraphe suivant. En C, la traduction conserve les deux renseignements. L’ancien avis pourrait faire croire à tort qu’une autre version va suivre.

Pour reproduire le test sur votre site de prévisualisation, gardez une capture de l’avis **et** relevez la langue déclarée sur la consigne elle-même ou sur le premier élément qui l’englobe et possède un attribut `lang`. Une capture seule ne permet pas de départager A et B. Si vous essayez aussi un lecteur d’écran, indiquez lequel et quelles voix sont activées. Le panneau de l’exercice lit le balisage HTML. La prononciation dépend aussi du logiciel et de ses réglages.

### Comparer deux lectures à voix haute

Gardez le même navigateur, le même lecteur d’écran et les mêmes voix pour A et B. En lecture continue, partez du titre « Atelier de reliure » et écoutez jusqu’à la consigne. Notez séparément ce qui se passe sur la phrase anglaise de l’avis et sur « Please use door 4 ». L’avis permet de vérifier si vous entendez déjà un changement de voix sur un passage balisé en anglais dans les deux fichiers.

| À relever | A | B |
| --- | --- | --- |
| Phrase anglaise de l’avis : qu’entendez-vous ? | | |
| Consigne d’entrée : qu’entendez-vous ? | | |

Avec votre relevé, indiquez les versions du navigateur et du lecteur d’écran, les voix française et anglaise disponibles et le réglage de changement automatique de langue. Si vous n’entendez aucune différence, consignez cette observation avec vos réglages. Le panneau « Afficher les langues déclarées » permet de vérifier le balisage séparément.

**D’où vient la question ?** L’Union postale universelle décrit un cas de publication en anglais sur la version française d’un site, avec un avis bilingue en attendant la traduction. L’atelier et les trois aperçus sont fictifs. Les critères du W3C sur la langue de la page et celle d’un passage expliquent pourquoi les deux vérifications se complètent. [Règles éditoriales de l’UPU, sections 5 et 9 (annexe 6, PDF en anglais)](https://www.upu.int/getmedia/1f4f61df-3ff5-4919-bf05-1477a804064a/UPU-RFP-Annex-6-Roles-Publishing-Routes-and-Editorial-Rules) · [Langue de la page](https://www.w3.org/Translations/WCAG22-fr/#language-of-page) · [Langue d’un passage](https://www.w3.org/Translations/WCAG22-fr/#language-of-parts)

Pour consigner ce que vous observez sur un aperçu de votre propre site, consultez le guide de Vaynerov Technologies. [Comment tester un lien de prévisualisation sans lire de code](https://vaynerov.com/fr/articles/test-a-preview-without-reading-code)
