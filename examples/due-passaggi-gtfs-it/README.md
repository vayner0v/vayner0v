# L’autobus torna in piazza. Quale passaggio ha 150 secondi di ritardo?

Alle 08:00 un autobus parte da Piazza. Dopo aver servito il Museo, torna in piazza e riparte alle 08:32. Sul tabellone della fermata compaiono entrambi i passaggi. Arriva un aggiornamento per la seconda partenza: quale riga deve cambiare?

## Prova sul tabellone

Queste quattro righe sono inventate per collaudare un’app di trasporto. Riguardano due corse programmate nella stessa giornata di servizio, con orari locali e senza servizio a frequenza.

| Corsa (`trip_id`) | Ordine (`stop_sequence`) | Fermata (`stop_id`) | Partenza prevista dall’orario |
| --- | ---: | --- | --- |
| GIRO | 10 | PIAZZA | 08:00:00 |
| GIRO | 30 | MUSEO | 08:14:00 |
| GIRO | 50 | PIAZZA | 08:32:00 |
| DIRETTA | 50 | FIERA | 08:45:00 |

Nell’aggiornamento GTFS Realtime, il descrittore della corsa indica `GIRO`. L’aggiornamento della fermata riporta `stop_id = PIAZZA`, `stop_sequence = 50` e `departure.delay = 150` secondi. In questo esempio manca un orario assoluto di partenza nell’aggiornamento.

1. Copri la colonna dell’ordine. Quante partenze corrispondono a **GIRO + PIAZZA**?
2. Ora guarda solo l’ordine. Quante righe portano il numero **50**?
3. Quale coppia di campi individua un solo passaggio? Scrivi la nuova previsione al secondo.

<details>
<summary>Confronta la tua risposta</summary>

**GIRO + PIAZZA** trova due partenze, alle 08:00 e alle 08:32. Il solo **50** trova la seconda partenza da Piazza e una partenza della DIRETTA da Fiera.

**GIRO + 50** individua il ritorno in piazza. Aggiungendo 2 minuti e 30 secondi alle 08:32:00 si ottiene **08:34:30**. L’aggiornamento lascia senza previsione diretta il passaggio delle 08:00. Il suo orario programmato resta 08:00.

</details>

## Ripeti la prova con SQLite

Scarica [la query con i quattro passaggi e l’aggiornamento](passaggi.sql). Nella cartella del file esegui il comando seguente.

```sh
sqlite3 -header -column :memory: < passaggi.sql
```

Le prime due colonne di confronto segnano con `1` le righe che ciascun abbinamento selezionerebbe. La colonna finale mostra l’ora solo dove l’aggiornamento si applica direttamente. Prova a cambiare da `50` a `10` **solo nella riga dell’aggiornamento**. La previsione dovrebbe spostarsi sul primo passaggio e diventare 08:02:30.

In GTFS Schedule, i valori di `stop_sequence` crescono lungo la corsa e possono avere intervalli. Il valore 50 non significa «cinquantesima fermata». Quando la stessa corsa visita più volte la stessa fermata, GTFS Realtime richiede la sequenza per distinguere i passaggi. Per un servizio reale occorre prima identificare la corretta istanza della corsa. La query considera una sola giornata e mostra l’abbinamento diretto. La propagazione di un ritardo alle fermate successive segue altre regole. [GTFS Schedule, stop_times.txt](https://gtfs.org/documentation/schedule/reference/#stop_timestxt) · [GTFS Realtime, StopTimeUpdate](https://gtfs.org/documentation/realtime/reference/#message-stoptimeupdate)

Per vedere gli stessi campi in un orario svizzero, il ricettario della piattaforma open data pubblica un esempio da Zurigo Triemli a Zurigo HB. Per confrontare due previsioni registrate in Ticino con l’orario di una singola corsa, vedi il precedente esercizio dello studio su Porza. [Ricettario svizzero, GTFS](https://opentransportdata.swiss/it/cookbook/timetable-cookbook/gtfs/) · [Le previsioni per Porza](../corse-notturne-lugano-it/README.md#alle-0105-che-cosa-sa-lapp)

Testo, dati di esempio e query a cura dell’assistente IA di Edward Amirain per Vaynerov Technologies.
