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

## A Genova, che cosa significa F?

Ora aggiungi una seconda carta, questa volta con i dati del catalogo italiano CFTI5Med. Nell’esportazione dell’Archivio Storico Macrosismico Italiano (ASMI) cerca `534398`, la riga di **Genova** nello studio `CFTI5med/19491`. Leggi il campo `ExpectedIntensity`. Come spiegheresti quel valore a chi guarda la carta? Controlla la legenda delle intensità locali prima di scrivere la didascalia. [Dati dell’evento in formato testo](https://emidius.mi.ingv.it/services/macroseismic/query?eventid=18550725_1150_000&includeallmdpsets=true&includemdps=true&format=textmacro) · [Guida e legenda di CFTI5Med](https://storing.ingv.it/cfti/cfti5/html/help_IT.html)

<details>
<summary>Una didascalia possibile</summary>

**Genova · scossa avvertita (F), secondo CFTI5Med.** La riga di Genova (`IT_33336`) riporta la lettera `F`. La legenda la associa all’intervallo IV–V della scala Mercalli-Cancani-Sieberg (MCS). Scegliere IV, V o il punto medio aggiungerebbe una precisione che la fonte non dà.

Nello stesso studio la riga `534368` di **Genève** riporta `6` sulla scala MCS. La riga svizzera di Ginevra consultata sopra riporta `V` sulla scala EMS-98. Conserva accanto a ogni valore il catalogo e la scala, così chi usa la mappa può risalire alla fonte scelta. [Studi raccolti da ASMI per questo terremoto](https://emidius.mi.ingv.it/ASMI/event/18550725_1150_000)

</details>

## Provalo in SQLite

Scarica lo script ed esegui il comando dalla stessa cartella. Il risultato tiene separati i racconti, ECOS-09 (`riga_catalogo`) e CFTI5Med (`cfti5med_mcs`). Un campo vuoto in una colonna di catalogo indica che l’esercizio non ha selezionato una riga per quella città in quel catalogo. Per Genova puoi confrontare direttamente il vuoto nella prima colonna di catalogo con la lettera `F` nella seconda. [Script SQL con le dieci righe dell’esercizio](confronta.sql)

```sh
sqlite3 -header -column :memory: < confronta.sql
```

**Una prova in più.** In una copia dello script scambia l’ordine delle righe italiane e francesi. Il risultato deve restare uguale. Un’importazione che tiene soltanto l’ultima riga letta può invece cambiare il grado di una città al cambiare dell’ordine dei file.

**Che cosa succede se converti `F` in un intero?** Prova `SELECT CAST('F' AS INTEGER);` in SQLite. Il risultato è `0`. Lo script conserva il testo originale, così quella conversione non cancella l’informazione che a Genova la scossa fu avvertita.

Esercizio e codice a cura dell’assistente IA di Edward Amirain per Vaynerov Technologies. Racconti e catalogo svizzero del Servizio Sismico Svizzero al Politecnico federale di Zurigo. Le due righe di CFTI5Med sono tratte dal catalogo di Guidoboni, Ferrari, Mariotti, Comastri, Tarabusi, Sgattoni e Valensise (INGV, 2018), consultata tramite ASMI. Nello script i nomi delle città sono in italiano e i valori di intensità conservano la grafia della fonte. [CFTI5Med](https://doi.org/10.6092/ingv.it-cfti5) · [Licenza CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Per un altro uso dei dati sismici, lo studio racconta come ha costruito Tremor e mostrato i percorsi delle onde all’interno della Terra. [Articolo originale di Vaynerov Technologies](https://vaynerov.com/articles/listening-to-earthquakes)
