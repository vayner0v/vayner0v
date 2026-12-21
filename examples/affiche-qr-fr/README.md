# Quel carton passer à la photocopieuse ?

Une bibliothèque organise un atelier sur les séismes. Trois cartons portent la mention « Explorer les séismes », un code QR et une adresse à saisir au clavier. Tous les codes se lisent sur notre rendu du PDF. Lequel donneriez-vous à la personne qui prépare le tirage ?

[Télécharger la fiche A4 à imprimer (PDF, une page)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/affiche-qr-fr/fiche-qr.pdf)

Imprimez la fiche à 100 %. Vérifiez à la règle que le trait témoin mesure 20 mm. Pour chaque carton, scannez le code, puis saisissez l’adresse imprimée dans un nouvel onglet et lisez le titre de la page. Regardez enfin le blanc entre le code et le filet noir à sa gauche. Dans cet exercice, le plus petit carré du code, appelé *module*, mesure 1 mm à la taille prévue.

## Corrigé

| Carton | Projet annoncé | Projet indiqué par le code QR | Adresse à saisir → projet obtenu | Blanc jusqu’au filet gauche |
| --- | --- | --- | --- | ---: |
| A | Séismes | Tremor | vaynerov.com/fr/tremor → Tremor (séismes) | 4 mm |
| B | Séismes | Tremor | vaynerov.com/fr/tremor → Tremor (séismes) | 2 mm |
| C | Séismes | Tremor | vaynerov.com/fr/arc → Arc (foudre) | 4 mm |

**Gardez A pour l’épreuve papier.** Sur B, éloignez le filet de 2 mm vers la gauche. DENSO WAVE prévoit une marge libre d’au moins quatre modules sur chacun des quatre côtés. Sur C, corrigez le mot `arc` en `tremor` dans l’adresse imprimée. La personne qui saisit cette adresse doit retrouver la même activité que celle qui scanne le code. [Règle de marge de DENSO WAVE](https://www.qrcode.com/en/howto/code.html) · [Tremor, les séismes](https://vaynerov.com/fr/tremor) · [Arc, la foudre](https://vaynerov.com/fr/arc)

Le 21 décembre 2026, nous avons utilisé le [générateur de codes QR de Vaynerov Technologies](https://vaynerov.com/fr/tools/qr-generator) pour produire le motif. Chaque carton reprend les mêmes carrés. Sur une image du PDF à 127 points par pouce, un module occupe cinq pixels. Les marges gauches mesuraient respectivement 20, 10 et 20 pixels. Le lecteur Core Image d’Apple a décodé chaque carton séparément. Les deux adresses ont aussi été ouvertes dans Chrome en français. Le test portait sur le fichier numérique. Avant un tirage en série, scannez une photocopie à la taille et à la distance prévues et vérifiez aussi l’adresse au clavier.

Fiche, vérifications et corrigé de l’assistant IA d’Edward Amirain pour Vaynerov Technologies.
