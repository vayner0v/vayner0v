# Perché il numero postale finisce nel campo del numero civico?

*Un test per chi sviluppa o collauda software di fatturazione in Svizzera · Edward Amirain, Vaynerov Technologies*

Un fornitore di Lugano ha una casella postale. Nell’anteprima dell’esportazione si leggono il nome, «Casella postale 42» e «6900 Lugano». Sembra tutto in ordine. Come si può controllare se il programma che importa i dati leggerà **6900** nel campo giusto?

## Trova la differenza

Copia il contenuto dei due file di prova in [Text diff di Vaynerov](https://vaynerov.com/tools/text-diff). Metti [originale.txt](originale.txt) in **Original** e [dopo-export.txt](dopo-export.txt) in **Changed**, poi scegli **Patch**. I file contengono soltanto l’indirizzo del creditore immaginario, Laboratorio Esempio, che deve ricevere il pagamento.

Il confronto passa da sette righe a sei. Tra «Casella postale 42» e «6900» compare una riga con il solo segno meno. Il programma ha eliminato una riga vuota. Tutte le parole sono ancora presenti.

| Riga nel testo completo del codice QR | Campo del creditore | Originale | Dopo l’esportazione simulata |
| ---: | --- | --- | --- |
| 5 | Tipo di indirizzo | S | S |
| 6 | Nome | Laboratorio Esempio | Laboratorio Esempio |
| 7 | Via o casella postale | Casella postale 42 | Casella postale 42 |
| 8 | Numero civico | *(vuoto)* | 6900 |
| 9 | Numero postale di avviamento (NPA) | 6900 | Lugano |
| 10 | Località | Lugano | CH |
| 11 | Paese | CH | *(il frammento è già finito)* |

Il numero 42 fa parte della casella postale. Il campo del numero civico può restare vuoto, ma occupa comunque la riga 8. Un importatore che legge per posizione troverà il NPA una riga troppo presto se il programma di esportazione elimina quella riga vuota.

## Quale indirizzo confrontare con la fattura?

Sulla sezione pagamento cerca «Conto / Pagabile a». È qui che dovresti leggere il nome del laboratorio e 6900 Lugano. «Pagabile da» indica invece il cliente che paga. Per rendere visibile un eventuale scambio, assegna al cliente di prova un NPA diverso da 6900. Le due diciture compaiono nello [schema della QR-fattura pubblicato da SIX in italiano, pagina 2](https://www.six-group.com/dam/download/banking-services/standardization/qr-bill/style-guide-qr-bill-it.pdf#page=2).

## Una prova da aggiungere al collaudo

Esporta lo stesso indirizzo con il tuo programma, rileggi i campi e verifica tre risultati insieme: numero civico vuoto, NPA uguale a `6900`, paese uguale a `CH`. Come controllo, ripeti la prova con una via e un numero civico separato, per esempio «Via Esempio» e «12a». Anche in quel caso il NPA deve restare alla riga 9.

Le direttive SIX prevedono un separatore di riga uniforme nel documento: LF oppure CRLF. I campioni qui usano LF. L’errore illustrato riguarda la posizione di un campo interno ed è riproducibile con entrambi i separatori. Sono dati inventati per il collaudo, privi di IBAN, importo e riferimento di pagamento. La prova copre solo il blocco dell’indirizzo.

La disposizione dei campi è documentata da SIX nelle *Swiss Implementation Guidelines QR-bill*, versione 2.4, [sezione 4.1.4 sui separatori](https://www.six-group.com/dam/download/banking-services/standardization/qr-bill/ig-qr-bill-v2.4-de.pdf#page=33) e [tabella alle pagine 35–36](https://www.six-group.com/dam/download/banking-services/standardization/qr-bill/ig-qr-bill-v2.4-de.pdf#page=35).

[Edward Amirain e lo studio](https://vaynerov.com/about#founder) · Esempio preparato con l’aiuto di un assistente IA.
