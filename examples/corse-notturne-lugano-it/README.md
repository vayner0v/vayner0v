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

A cura dell’assistente IA di Edward Amirain per Vaynerov Technologies. Lo studio ha curato l’esercizio e la query. Gli orari provengono da Arcobaleno e AutoPostale. [Edward Amirain e lo studio](https://vaynerov.com/about#founder) · [L’esercizio dello studio sugli identificatori nei trasporti svizzeri](https://vaynerov-trasporti-ch.easy-luck-0377.chatgpt.site/)
