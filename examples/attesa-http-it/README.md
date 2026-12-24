# Il tabellone ha ricevuto 200. Può già mostrare l’orario?

Un tabellone di quartiere deve mostrare l’ora di un incontro. Il server risponde con lo stato HTTP 200 e invia i primi tre caratteri, `19:`. Poi tace. Che cosa dovrebbe vedere chi aspetta davanti allo schermo?

Per chi sviluppa o collauda un servizio web, «attendi al massimo mezzo secondo» lascia aperta una domanda. Quale evento fa fermare il timer?

## Prima di eseguire la prova

| Caso | Che cosa fa il piccolo server | Che cosa prevedi? |
| --- | --- | --- |
| A | Accetta la richiesta e tiene aperta la connessione. Al secondo tentativo sullo stesso indirizzo invia subito `19:00`. | Il primo tentativo arriva a leggere uno stato HTTP? Il secondo recupera l’orario? |
| B | Invia lo stato 200 e `19:`. Trattiene gli ultimi due caratteri finché la prova gli dà il via. | Se è già trascorso un secondo, la lettura del testo è terminata? |

Con Node.js 24, apri [prova.mjs](./prova.mjs), scarica il file con il pulsante «Download raw file» e avvia il comando dalla cartella in cui hai salvato il file. Lo script apre un server sul tuo computer, usa una porta libera e la chiude alla fine. Non richiede pacchetti aggiuntivi.

```sh
node prova.mjs
```

## Confronta il risultato

**A.** Il timer interrompe la prima richiesta mentre aspetta le intestazioni. Il server ha visto la richiesta, ma il programma non ha ricevuto uno stato HTTP. Il secondo tentativo usa un timer nuovo e legge tutti e cinque i caratteri.

**B.** Appena arrivano le intestazioni, `fetch()` restituisce la risposta e il programma disattiva il timer. Dopo un secondo `parziale.text()` sta ancora aspettando. Quando il server invia `00` e chiude il corpo della risposta, la lettura restituisce finalmente `19:00`.

Per collaudare il tuo tabellone, riproduci il caso B nel tuo ambiente e osserva che cosa mostra dopo il limite scelto dal tuo team. Se deve mantenere visibile l’ultimo orario confermato, scrivilo nel criterio di accettazione. Nella segnalazione annota separatamente quando sono arrivate le intestazioni, quando è stato disponibile l’orario completo e che cosa si leggeva sullo schermo nel frattempo.

La nota dello studio su Orrery, Tremor e Backbone descrive un limite di 20 secondi per l’arrivo delle intestazioni. Qui il mezzo secondo serve a rendere rapida la prova locale. Il tabellone e l’incontro sono inventati. [Nota tecnica originale di Vaynerov Technologies](https://vaynerov.com/articles/every-spinner-needs-a-deadline) · [Guida MDN a Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch#handling_the_response)

Esercizio preparato dall’assistente IA di Edward Amirain per Vaynerov Technologies.
