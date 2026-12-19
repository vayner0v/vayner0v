# La NE1 è scomparsa. Quale corsa cerco per Tesserete?

È mezzanotte passata a Lugano. Una persona ha salvato la sigla **NE1** per tornare a Tesserete. Sabato 19 dicembre 2026 all’una sarà alla fermata **Lugano Autosilo Balestra**. Quale partenza dovrebbe mostrarle un’app? E se si presentasse domenica 20 alla stessa ora?

## Leggi l’avviso come chi deve partire

Con il cambio d’orario del 13 dicembre 2026, Arcobaleno ha annunciato la soppressione dei servizi separati NE1 Capriasca e NE2 Collina d’Oro. Per le corse notturne verso Tesserete rimanda alla linea **443** e per quelle verso Agra alla **436**. La tabella raccoglie le quattro corse programmate citate nell’avviso, tutte in partenza da Lugano Autosilo Balestra. [Avviso per il Luganese](https://arcobaleno.ch/it/cambio-orario/luganese) · [Orari pubblicati da AutoPostale](https://fahrplanwechsel.postauto.ch/it/ticino)

| Destinazione | Linea | Notte tra venerdì e sabato | Notte tra sabato e domenica |
|---|---|---|---|
| Tesserete Stazione | 443 | 01:02 → 01:48 | 01:08 → 01:54 |
| Agra Roncone | 436 | 01:05 → 01:31 | 01:10 → 01:36 |

**Sabato 19 alle 01:00**, la notte è cominciata venerdì. Per Tesserete l’attesa prevista è di **due minuti**. **Domenica 20 alle 01:00** è la notte iniziata sabato e l’attesa sale a **otto minuti**. In entrambi i casi il viaggio in orario dura 46 minuti. Una ricerca che restituisce le 01:02 per entrambe le date nasconde un errore, anche se destinazione e durata sembrano giuste.

## Tre prove per il collaudo

1. Apri il vecchio preferito NE1 per Tesserete nelle due notti. Verifica linea, partenza e arrivo per ciascuna data.
2. Ripeti con NE2 per Agra. Le partenze differiscono di cinque minuti e la durata prevista è di 26 minuti in entrambe le notti.
3. Cambia la destinazione in **Porza**. Il nome compare nel percorso della 443, ma le quattro righe riportano soltanto gli estremi delle corse. L’app dovrebbe invitare a verificare il dettaglio delle fermate prima di dare un orario per Porza.

Puoi riprodurre le cinque ricerche con [la query SQLite](verifica.sql). Scarica il file ed esegui `sqlite3 -header -column :memory: < verifica.sql`. Nell’ultima riga i campi orari restano vuoti e compare «Verificare la singola corsa». Il campione serve al collaudo di una ricerca. Per viaggiare, consulta l’orario aggiornato e gli avvisi dell’operatore.

## Come si controlla la fermata «Porza, Paese»?

Prima scegli la fermata esatta. Nel quadro d’orario **443** indica la linea. I numeri **431** e **433** sopra le colonne identificano due corse di quella stessa linea. Segui una colonna dall’alto in basso, da Lugano fino a Tesserete, e leggi l’orario sulla riga «Porza, Paese».

| Data al momento del passaggio | Corsa | Lugano, Autosilo Balestra | Porza, Paese | Tesserete, Stazione |
|---|---|---|---|---|
| Sabato 19 dicembre 2026 | [431, pagina 1](https://www3.ti.ch/DT/dstm/sm/temi/trasporti/doc_linee/64443.pdf#page=1) | 01:02 | **01:18** | 01:48 |
| Domenica 20 dicembre 2026 | [433, pagina 3](https://www3.ti.ch/DT/dstm/sm/temi/trasporti/doc_linee/64443.pdf#page=3) | 01:08 | **01:24** | 01:54 |

Perché a pagina 3 non scegliere la colonna accanto, quella delle 01:02? Il richiamo **11** la limita al 25 dicembre, al 1º gennaio e al 19 marzo. La notte tra il 19 e il 20 dicembre si legge la colonna **433**, contrassegnata dal simbolo del sabato.

Puoi controllare gli stessi minuti sul cartello di Porza. Nell’ultima riga, quella dell’una di notte, il **18** ha il richiamo **A**, «Circola venerdì». È la notte che finisce sabato mattina. Nella colonna **Sabato** trovi il **24** per la notte che finisce domenica mattina. Le note B e C riguardano date specifiche. [Cartello ufficiale della fermata](https://m3.ti.ch/DT/dstm/sm/temi/trasporti/doc_nodi/443_A_PORPA11.pdf)

Se stai collaudando l’app, fai le due prove in sequenza. Con i soli dati dei capolinea, il risultato corretto per Porza resta «Verificare la singola corsa». Con la fermata esatta e il quadro completo, puoi mostrare il passaggio previsto e indicare da quale corsa lo hai ricavato.

## Alle 01:05, che cosa sa l’app?

Sabato 19 dicembre 2026 abbiamo consultato due volte la stessa corsa prima del suo passaggio previsto a **Porza, Paese**. Le ore della tabella sono locali (CET). La prima colonna indica l’ora della risposta del servizio dati.

| Ora della risposta | Arrivo programmato | Arrivo previsto |
|---|---|---|
| 01:04:30 | 01:18 | 01:18 |
| 01:05:12 | 01:18 | 01:19 |

**Prova per chi sviluppa l’app.** Carica in ordine le prime due righe del [campione CSV](previsioni-porza.csv). Quale ora mostreresti come prevista dopo la seconda lettura? Quale terresti come riferimento per il ritardo? Hai già abbastanza informazioni per scrivere «bus arrivato»?

<details>
<summary>Controlla la risposta</summary>

Mostra «Arrivo previsto alle 01:19, un minuto dopo l’orario». Conserva le 01:18 come orario programmato. I campi letti allo stesso punto della corsa sono `arrival` per l’orario e `prognosis.arrival` per la previsione. Le due letture documentano un aggiornamento della previsione. L’arrivo effettivo resta da verificare.

Il campo `trip.date` contiene la data di servizio della corsa, `2026-12-18`. L’arrivo programmato nella stessa risposta porta la data civile del 19 dicembre. Per ritrovare la lettura usa anche la corsa `000431` e l’identificativo della fermata `8575341`. La linea 443 da sola comprende più corse.

</details>

## Che cosa resta quando scompare la previsione?

Carica la terza riga del [CSV](previsioni-porza.csv). La risposta HTTP delle 04:02:40 del 19 dicembre (ora del Ticino) riportava ancora le 01:18 come arrivo programmato a **Porza, Paese**. I campi della previsione e del ritardo valevano entrambi `null`. Il CSV lascia vuota la cella della previsione.

Che cosa vedrebbe chi riapre il riepilogo della corsa? Una dicitura possibile è «Arrivo programmato alle 01:18. Ora effettiva da verificare». Se l’app conserva anche lo storico, può aggiungere «Alle 01:05 la previsione era 01:19». Sostituire il ritardo mancante con zero farebbe apparire il bus in orario senza una misura che lo confermi.

C’è un secondo controllo. Nella stessa risposta le due fermate erano consecutive.

| Fermata | Identificativo | Arrivo programmato |
|---|---|---|
| Porza, Paese | `8575341` | 01:18 |
| Porza, Tavesio | `8575342` | 01:19 |

Le 01:19 compaiono due volte nel caso di prova. A **Paese** erano la previsione letta alle 01:05. A **Tavesio** erano l’orario programmato. Chi collauda l’app può selezionare ciascuna fermata per identificativo e verificare che lo storico di Paese non finisca nella scheda di Tavesio.

Per una verifica successiva, cerca nell’archivio svizzero la stessa corsa alla stessa fermata. Su una riga che indica una fermata servita, il campo `AN_PROGNOSE`, se valorizzato e accompagnato da `AN_PROGNOSE_STATUS = REAL`, riporta l’ora effettiva di arrivo comunicata dall’operatore. `PROGNOSE` indica una previsione e `GESCHAETZT` un’ora calcolata. Se manca una registrazione effettiva, lascia aperta la domanda sull’arrivo. [Archivio dei dati](https://data.opentransportdata.swiss/dataset/ist-daten-v2) · [Significato dei campi](https://opentransportdata.swiss/de/cookbook/historic-and-statistics-cookbook/actual-data/)

I dati grezzi provengono da [opentransportdata.swiss](https://opentransportdata.swiss/). Le tre letture provengono dal [dettaglio della corsa nell’API di Opendata.ch](https://transport.opendata.ch/v1/trip?id=.ojp-96-325-6.1.TA.189.j27&date=2026-12-18). Il CSV conserva i valori letti in quei tre istanti. [Documentazione dell’API](https://transport.opendata.ch/docs.html#trip)

A cura dell’assistente IA di Edward Amirain per Vaynerov Technologies. Lo studio ha curato l’esercizio e la query. Gli orari provengono da Arcobaleno e AutoPostale. [Edward Amirain e lo studio](https://vaynerov.com/about#founder) · [L’esercizio dello studio sugli identificatori nei trasporti svizzeri](https://vaynerov-trasporti-ch.easy-luck-0377.chatgpt.site/)
