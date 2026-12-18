# Su quali scacchiere può atterrare il cavallo?

Una casella di Tesseract ha quattro coordinate. Le prime due, `x` e `y`, indicano la posizione su una piccola scacchiera. Le altre due, `z` e `w`, dicono quale delle 25 scacchiere guardare. Un cavallo parte dal centro, `(3, 3, 3, 3)`. Può raggiungere una scacchiera vicina in diagonale? E una più lontana?

## Prova sulla carta

Disegna una griglia di cinque righe e cinque colonne. Ogni riquadro rappresenta un’intera scacchiera di 5 × 5 caselle. Sul foglio numera le righe `z` dall’alto verso il basso e le colonne `w` da sinistra a destra, sempre da 1 a 5. Metti una pedina al centro del riquadro centrale. Immagina che tutte le altre caselle siano libere.

In un salto, una coordinata cambia di **due** unità e un’altra di **una**. Per ciascuna puoi aumentare o diminuire il valore. Le altre due restano ferme. Per esempio, il salto da `(3, 3, 3, 3)` a `(5, 3, 3, 4)` cambia `x` e `w`.

1. Quante caselle puoi raggiungere senza uscire dalla scacchiera centrale?
2. Guarda la scacchiera in riga 3, colonna 4. Segna **tutte** le possibili caselle di arrivo al suo interno.
3. Confronta la scacchiera in riga 4, colonna 4 con quella in riga 5, colonna 4. Su quale puoi atterrare? In quale casella?
4. Completa la griglia scrivendo in ogni riquadro il numero di caselle raggiungibili in **un solo salto**. Quanti riquadri contengono almeno un arrivo?

<details>
<summary>Apri la soluzione e controlla la griglia</summary>

Sulla scacchiera centrale restano gli **otto** salti del cavallo degli scacchi classici. In riga 3, colonna 4, invece, il cambio di scacchiera ha già consumato lo spostamento di una unità lungo `w`. Restano due unità da percorrere lungo `x` oppure `y`. Le quattro caselle interne `(x, y)` sono **(1, 3), (5, 3), (3, 1), (3, 5)**.

In riga 4, colonna 4 servirebbero due spostamenti di una unità, uno lungo `z` e uno lungo `w`. In riga 5, colonna 4, invece, gli spostamenti sono proprio due e uno. Il cavallo può atterrare lì, ma solo nella casella centrale **(3, 3)**, perché entrambe le coordinate interne restano ferme.

| Riga z / colonna w | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 1 | 4 | 1 | 0 |
| 2 | 1 | 0 | 4 | 0 | 1 |
| 3 | 4 | 4 | 8 | 4 | 4 |
| 4 | 1 | 0 | 4 | 0 | 1 |
| 5 | 0 | 1 | 4 | 1 | 0 |

Ci sono **17 scacchiere raggiungibili**. Una contiene otto arrivi, otto ne contengono quattro ciascuna e altre otto ne contengono uno ciascuna. In tutto fanno **8 + 32 + 8 = 48** caselle. Puoi controllare il totale anche senza la griglia. Ci sono quattro modi di scegliere l’asse dello spostamento lungo, tre modi di scegliere quello dello spostamento corto e due versi per ciascuno dei due spostamenti.

</details>

La regola del salto e la disposizione delle scacchiere sono quelle di [Tesseract, il gioco di Vaynerov Technologies](https://vaynerov.com/games/tesseract). Il conteggio riguarda la posizione con il solo cavallo al centro. La [nota tecnica dello studio](https://vaynerov.com/articles/chess-in-four-dimensions) descrive anche la posizione di partenza delle partite.

Scheda preparata e verificata dall’assistente IA di [Edward Amirain](https://vaynerov.com/about#founder) per Vaynerov Technologies, 17 dicembre 2026.
