# A Ginevra IV o VI? Segui la riga del catalogo

Stai preparando una mappa per la classe. Alla voce «Ginevra» hai spazio per un solo grado di intensità. Apri il racconto del terremoto di Stalden-Visp del 25 luglio 1855 sul sito del Servizio Sismico Svizzero (SED). Il paragrafo italiano assegna **IV** a Ginevra e a Zurigo. Nello stesso passaggio in francese trovi **VI** per entrambe. Quale numero inseriresti in una mappa intitolata «Intensità secondo il catalogo ECOS-09»? [Racconto italiano, sezione «Visp 1855»](https://www.seismo.ethz.ch/it/earthquake-country-switzerland/earthquake-regions/valais/) · [Versione francese, sezione «Visp 1855»](https://seismo.ethz.ch/fr/earthquake-country-switzerland/earthquake-regions/valais/)

## Dieci minuti con le fonti aperte

1. Nella scheda del sisma controlla data e ora: **25 luglio 1855, 11:50 UTC**. Annota separatamente la magnitudo stimata e l’intensità massima. [Scheda ECOS-09](https://ecos09.seismo.ethz.ch/detail.html?id=-30128.00000)
2. Apri la lista delle intensità locali. Cerca **Genève** (CAP 1201) e **Zürich** (CAP 8001). Per ogni città trascrivi il valore nell’ultima colonna, anche se ti sorprende. [Intensità per località, stesso evento](https://ecos09.seismo.ethz.ch/intensities.html?id=-30128.00000)
3. Una compagna propone di fare la media di 4 e 6 e di scrivere V accanto a entrambe le città. Verifica la proposta sulle due righe. Poi rileggi la frase su **Genova** nei racconti. Come la mostreresti a chi legge, se avessi solo quei due testi?

<details>
<summary>Confronta i risultati</summary>

| Località | Racconto italiano | Racconto francese | Riga ECOS-09 consultata |
| --- | --- | --- | --- |
| Ginevra | IV | VI | V |
| Zurigo | IV | VI | VI |
| Genova | avvertito, senza grado indicato | avvertito, senza grado indicato | non consultata per questa attività |

A Ginevra la media dà per caso lo stesso numero della riga del catalogo. A Zurigo darebbe ancora V, mentre la riga dice VI. Le due pagine sono versioni dello stesso racconto del SED. Fare la media dei numeri romani trasformati in cifre non ricostruisce gli effetti osservati in una città.

La scheda indica una magnitudo stimata di **6,2** per il terremoto e un’intensità massima di **VIII**. Per la mappa puoi scrivere «Ginevra, intensità V secondo ECOS-09» e conservare a parte le due letture discordanti. Per Genova, dai due racconti si ricava «avvertito». Uno zero sulla mappa farebbe perdere questa informazione. [Dati dell’evento](https://ecos09.seismo.ethz.ch/detail.html?id=-30128.00000) · [Dati locali](https://ecos09.seismo.ethz.ch/intensities.html?id=-30128.00000)

</details>

## Provalo in SQLite

Lo script conserva una riga per fonte e località. Mostra il valore della riga ECOS-09 consultata e, in una colonna separata, segnala le divergenze fra i due racconti. Per Genova resta un campo vuoto nella colonna del catalogo. Scarica il file ed esegui il comando dalla stessa cartella. [Script SQL con le otto righe dell’esercizio](confronta.sql)

```sh
sqlite3 -header -column :memory: < confronta.sql
```

**Una prova in più.** In una copia dello script scambia l’ordine delle righe italiane e francesi. Il risultato deve restare uguale. Un’importazione che tiene soltanto l’ultima riga letta può invece cambiare il grado di una città al cambiare dell’ordine dei file.

Esercizio e codice a cura dell’assistente IA di Edward Amirain per Vaynerov Technologies. Le schede e i dati storici sono del Servizio Sismico Svizzero al Politecnico federale di Zurigo. Per un altro uso dei dati sismici, lo studio racconta come ha costruito Tremor e mostrato i percorsi delle onde all’interno della Terra. [Articolo originale di Vaynerov Technologies](https://vaynerov.com/articles/listening-to-earthquakes)
