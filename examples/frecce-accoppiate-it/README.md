# Due frecce, sedici posizioni: quali si possono raggiungere?

Un laboratorio di informatica per la scuola media · Edward Amirain e Vaynerov Technologies

Hai due frecce di carta, una a sinistra e una a destra. All’inizio puntano entrambe a nord. Alla fine vuoi che la freccia sinistra punti di nuovo a nord e quella destra a est. Sembra una mossa da niente. Eppure hai solo questi due comandi:

| Comando | Freccia sinistra | Freccia destra |
| --- | --- | --- |
| Insieme | Un quarto di giro in senso orario | Un quarto di giro in senso orario |
| Opposte | Un quarto di giro in senso orario | Un quarto di giro in senso antiorario |

## Provate in coppia

1. Disegnate una rosa dei venti per ciascuna freccia. Una persona sceglie il comando, l’altra muove le frecce e annota la coppia risultante, prima la sinistra e poi la destra. Per scaldarvi, provate a raggiungere **sud, nord** in due mosse.
2. Ripartite da **nord, nord**. Potete arrivare a **nord, est**? Dopo qualche tentativo, cercate una ragione che valga anche per una sequenza di cento mosse.
3. Su un foglio preparate una tabella con quattro righe per la sinistra e quattro colonne per la destra. Segnate le coppie che riuscite a raggiungere. Come potete essere sicuri di averle trovate tutte?

**Per provare al computer:** [scaricate il simulatore HTML](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/frecce-accoppiate-it/frecce.html) e aprite il file nel browser. Funziona anche senza connessione. I pulsanti si possono usare con la tastiera e le direzioni sono scritte per esteso.

<details>
<summary>Soluzione ragionata per chi conduce il laboratorio</summary>

**Sud, nord** si ottiene con *Insieme* e poi *Opposte*: la freccia sinistra fa due quarti di giro, quella destra torna al punto di partenza.

**Nord, est** è impossibile. Guardate l’asse su cui si trova ciascuna freccia. A ogni comando, entrambe passano dall’asse nord–sud all’asse est–ovest o viceversa. Partono sullo stesso asse e restano sempre sullo stesso asse, anche quando puntano in versi opposti. Questa è una proprietà che ogni mossa conserva: in informatica e in matematica si chiama *invariante*.

**Esattamente otto coppie.** Per trovare le quattro coppie in cui le frecce puntano nello stesso verso, partite da nord, nord e date il comando *Insieme* zero, una, due o tre volte. Per le altre quattro, raggiungete prima sud, nord e poi usate ancora *Insieme* zero, una, due o tre volte. Le otto caselle rimaste combinano un asse verticale con uno orizzontale.

</details>

L’idea della rotazione viene da [Project Starforge di Vaynerov Technologies](https://vaynerov.com/games/starforge), dove si orientano tubi per collegare una sorgente a un reattore. I due comandi accoppiati sono regole inventate per questo laboratorio. La [prima scheda su Starforge](../../worksheets/starforge-de-it.md) usa tubi che si ruotano uno alla volta.

Attività e simulatore preparati con assistenza di IA. [Edward Amirain, fondatore di Vaynerov Technologies](https://vaynerov.com/about).
