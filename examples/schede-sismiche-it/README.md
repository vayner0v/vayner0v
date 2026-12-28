# Tre schede, due terremoti. Quali schede abbineresti?

Nella redazione del giornale scolastico arrivano tre schede del Servizio Sismico Svizzero (SED). Per l’archivio serve una pagina per ogni terremoto. Una compagna raggruppa le schede in base alla località indicata e ottiene due pagine. Il numero è giusto. E il contenuto?

| Scheda | Punto di riferimento riportato | Data e ora locale della scossa | Magnitudo riportata |
| --- | --- | --- | --- |
| A | Circa 6 km a ovest di Linthal | 6 marzo 2017, 21:12 | 4,6 |
| B | Circa 3 km a nord-est di Urnerboden | 6 marzo 2017, 21:12 | 4,6 |
| C | Linthal GL | 18 ottobre 2026, 04:37:40 | 4,0 |

Su un foglio disegna due riquadri. Scrivi in ciascuno le lettere delle schede che terresti sulla stessa pagina. Poi ripeti l’operazione usando soltanto i nomi delle località. Quale scheda finisce insieme ad A in ciascuno dei due raggruppamenti?

<details>
<summary>Confronta i tuoi abbinamenti</summary>

**Prima pagina: A e B.** I due testi del SED descrivono la scossa principale del 6 marzo alla stessa ora e con la stessa magnitudo. Per indicare dove si trovava l’epicentro, un testo parte da Linthal e guarda verso ovest. L’altro parte da Urnerboden e guarda verso nord-est. I 6 e i 3 km sono distanze da due punti di riferimento diversi.

**Seconda pagina: C.** Nella scheda di Linthal del 2026 trovi anche le 02:37:40 UTC. È la stessa scossa che la scheda colloca alle 04:37:40 locali. Il 19 ottobre è la data dell’aggiornamento.

Usando solo il nome della località, finiresti con **A e C insieme** e **B da sola**. Avresti ancora due pagine, ma quella di Linthal metterebbe nello stesso articolo due terremoti avvenuti a nove anni di distanza.

</details>

**Una prova per chi costruisce l’archivio.** Dopo un’importazione, apri la pagina del 2017 e controlla che contenga i collegamenti ad A e B. Apri quella del 2026 e controlla che contenga solo C. Un test che si limita a contare le pagine passerebbe anche con gli abbinamenti sbagliati.

## Controlla le fonti

- [A · Bollettino in italiano sulla Svizzera centrale, SED](https://seismo.ethz.ch/it/news-and-services/bssed-imagewithtext/Home-Terremoto-largamente-avvertito-nella-Svizzera-centrale/)
- [B · Descrizione della scossa principale di Urnerboden, SED](https://www.seismo.ethz.ch/it/news-and-services/bssed-imagewithtext/Home-Breve-descrizione-del-terremoto-di-Urnerboden-6-marzo-magnitudo-4.6-00002/)
- [C · Scheda del 18 ottobre 2026 con ora locale, ora UTC e ultimo aggiornamento, SED](https://www.seismo.ethz.ch/it/earthquakes/switzerland/eventpage.html?date_ch=2026-10-18&magnitude=4.0&originId=%27c21pOmNoLmV0aHouc2VkL3NjMjVhZy9PcmlnaW4vTkxMLjIwMjYxMDE5MTUxMTQwLjU2NDgzOC4xNjgzMDY%3D%27&region=Linthal+GL&time_ch=04%3A37)

Esercizio e verifica delle fonti a cura dell’assistente IA di Edward Amirain per Vaynerov Technologies. Per misurare sulla carta le distanze fra l’epicentro del 2017, il paese e la stazione, apri la scheda dello studio [in francese](../../worksheets/linthal-fr.md) o [in tedesco](../../worksheets/linthal-de.md).

## Chi firma la posizione e chi firma la magnitudo?

Per la carta dei Grigioni del giornale scolastico hai scaricato due righe da ComCat, il catalogo dell’USGS. In entrambe, la colonna `net` contiene `us`. Un collega propone di mettere «Dati USGS» sotto ogni punto. La redattrice vuole sapere anche chi ha calcolato la posizione dell’epicentro e chi ha determinato la magnitudo. Che cosa scriveresti?

Apri i due CSV originali. Per ciascuna riga prendi il valore da `mag`, il tipo di magnitudo da `magType` e i due codici da `locationSource` e `magSource`. Cerca i codici nell’elenco dei contributori. Nei CSV il separatore è la virgola e il punto indica i decimali.

| Scheda da aprire | Didascalia da completare |
| --- | --- |
| [Cazis, 21 gennaio 2008 · CSV](https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&eventid=usp000fx61) | 4 km a nord di Cazis. Magnitudo locale __. Localizzazione di __. Magnitudo di __. |
| [Scharans, 17 febbraio 1992 · CSV](https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&eventid=usp000536g) | 4 km a nord-nord-est di Scharans. Magnitudo locale __. Localizzazione di __. Magnitudo di __. |

<details>
<summary>Confronta le didascalie</summary>

**Cazis.** Il catalogo riporta una magnitudo locale di 4,2. La localizzazione è del Servizio Sismico Svizzero a Zurigo (`zur`). La magnitudo è dell’osservatorio di Gräfenberg in Germania (`grf`).

**Scharans.** La magnitudo locale è 4,5. La localizzazione è del National Earthquake Information Center dell’USGS (`us`). La magnitudo è dell’osservatorio geofisico dell’Università di Monaco di Baviera a Fürstenfeldbruck (`fur`).

</details>

**Una prova per chi esporta la carta.** Se il programma copia `net` in entrambe le colonne dei crediti, su quattro attribuzioni ne azzecca una sola. Confronta prima le colonne di Cazis, poi quelle di Scharans. Il solo abbinamento corretto è la localizzazione di Scharans. Nella legenda puoi citare ComCat per il catalogo e tenere i due crediti accanto a ciascun punto.

[Definizioni dei campi ComCat](https://earthquake.usgs.gov/data/comcat/data-eventterms.php#locationSource) · [Contributori ZUR](https://earthquake.usgs.gov/data/comcat/contributor/zur/), [GRF](https://earthquake.usgs.gov/data/comcat/contributor/grf/), [US](https://earthquake.usgs.gov/data/comcat/contributor/us/) e [FUR](https://earthquake.usgs.gov/data/comcat/contributor/fur/).

L’esercizio è a cura dell’assistente IA di Edward Amirain per Vaynerov Technologies. Nel [racconto del progetto Tremor](https://vaynerov.com/articles/tremor-is-live) lo studio spiega come rappresenta i terremoti dei feed recenti dell’USGS. Per queste due didascalie abbiamo consultato i record storici di ComCat.
