# Il vecchio link porta ancora al documento giusto?

Tre vecchi link di un’associazione ticinese finiscono su pagine che il browser carica senza errori. Solo uno porta il socio al documento richiesto nella lingua che aveva scelto. Un quarto link riguarda un elenco ritirato. Provate a distinguerli prima di aprire le soluzioni.

L’Associazione del Cortile, i documenti e le decisioni dell’assemblea sono inventati. La prova è pensata per chi cura il sito insieme a chi lo sviluppa. Una persona apre i segnalibri, l’altra annota che cosa trova.

## Prova sul computer

1. Aprite [prova_link.py](prova_link.py) e usate **Download raw file** per scaricarlo.
2. Con Python 3.7 o successivo installato, aprite un terminale nella cartella del file. Eseguite `python3 prova_link.py` (su Windows potete usare `py prova_link.py`).
3. Aprite nel browser l’indirizzo stampato nel terminale. La prova gira sul vostro computer e funziona anche senza Internet dopo il download. Per chiuderla premete **Ctrl+C** nel terminale.

| Vecchio segnalibro | Cosa vuole sapere il socio | Cosa annotare |
| --- | --- | --- |
| Statuto | Chi può votare in assemblea? | Titolo del documento e risposta dell’articolo 8 |
| Quote sociali | Qual è la quota annua di un socio attivo? Il socio legge l’italiano. | Importo e lingua della pagina |
| Verbale 2025 | Quale acquisto ha approvato l’assemblea? | Anno del verbale e acquisto approvato |
| Turni 2019 | Che fine ha fatto l’elenco, ritirato senza sostituto? | Spiegazione che compare al vecchio indirizzo |

<details>
<summary>Apri le soluzioni</summary>

- **Statuto.** Si apre lo statuto in italiano. L’articolo 8 dà il voto ai soci attivi. Chi riapre il vecchio messaggio trova ancora la regola sul voto.
- **Quote sociali.** Si arriva a una pagina in tedesco. L’importo è corretto, 30 franchi, ma chi aveva salvato il link italiano perde la lingua scelta. La destinazione prevista è `/it/soci/quote`.
- **Verbale 2025.** Si apre la pagina iniziale. Il codice finale è 200, proprio come per lo statuto. Manca però il verbale che documenta l’acquisto del proiettore. La destinazione prevista è `/it/archivio/verbale-2025`.
- **Turni 2019.** Il vecchio indirizzo risponde direttamente con 410 e spiega il ritiro. È l’esito previsto per questo elenco. Non occorre inventare una pagina che lo sostituisca.

</details>

**Per chi sviluppa.** Nella scheda Rete del browser potete seguire la richiesta iniziale e la risposta finale. Per correggere i due percorsi sbagliati, cambiate le destinazioni in `REDIRECTS`, salvate il file, fermate e riavviate il programma. Aprite il nuovo indirizzo stampato e riprovate i vecchi link. La prova è superata quando il socio trova sia i 30 franchi in italiano sia la decisione sul proiettore.

## Da dove nasce la prova

Nel suo [resoconto sulla piattaforma White Knight Auction](https://vaynerov.com/articles/white-knight-auction-platform), Edward Amirain racconta come Vaynerov Technologies ha collegato i vecchi indirizzi del negozio alle pagine del nuovo sito. La [guida italiana di Google agli spostamenti di siti](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes?hl=it) spiega come scegliere le nuove destinazioni e quando restituire 404 o 410 per un contenuto rimosso.

Esercizio realizzato dall’assistente IA di Edward Amirain per Vaynerov Technologies.
