# Due fotografie con la segnatura 017. Chi le ha scattate?

Stai per mettere online una piccola mostra. Apri l’anteprima: sotto *La pesa del mulino* compare «Foto di Lea Meli». La fotografia proviene dall’Archivio della Valle. Puoi pubblicare quel credito?

In Ticino una stessa collezione fotografica può essere consultabile in più cataloghi. La Fondazione Pellegrini Canevascini racconta come le fotografie scattate prima del 1945 e conservate nei suoi fondi siano state descritte sia nel catalogo dell’Archivio di Stato sia in Memobase. La prova qui sotto usa tre schede inventate, due archivi immaginari e nessuna immagine della Fondazione. [La collezione fotografica della Fondazione](https://fpct.ch/i-documenti-fotografici/)

## Dalle schede ai cartellini

Queste sono le schede di partenza. I due archivi assegnano le segnature separatamente. In questi dati, se il campo del fotografo è vuoto, significa che l’archivio non ha identificato chi ha scattato la foto.

| Archivio | Segnatura | Titolo | Fotografo indicato nella scheda |
| --- | --- | --- | --- |
| RIVA · Archivio della Riva | `017` | Il varo del battello | Lea Meli |
| VALLE · Archivio della Valle | `017` | La pesa del mulino | *Campo vuoto* |
| VALLE · Archivio della Valle | `024` | Il ponte in restauro | Studio Ghiaia |

Nell’anteprima i cartellini sono ordinati diversamente:

| Titolo | Archivio e segnatura | Credito visualizzato |
| --- | --- | --- |
| Il ponte in restauro | VALLE · `024` | Foto di Studio Ghiaia |
| La pesa del mulino | VALLE · `017` | Foto di Lea Meli |
| Il varo del battello | RIVA · `017` | Fotografo non identificato |

Tutti e tre i titoli ci sono. Anche i nomi degli archivi e l’elenco dei crediti coincidono con quelli attesi. Prima di aprire la soluzione, scrivi i due cartellini da correggere e quello che lasceresti com’è.

<details>
<summary>Confronta i tuoi cartellini con le schede</summary>

- **Il varo del battello** — Archivio della Riva, segnatura `017`. **Foto di Lea Meli.** È la scheda della Riva a identificarla.
- **La pesa del mulino** — Archivio della Valle, segnatura `017`. **Fotografo non identificato.** L’archivio conserva la foto. Il suo nome non riempie il campo del fotografo.
- **Il ponte in restauro** — Archivio della Valle, segnatura `024`. **Foto di Studio Ghiaia.** Questo cartellino è già corretto.

I crediti delle due foto con segnatura `017` si sono scambiati di posto. Per collaudare l’esportazione, ritrova ogni scheda con la coppia *archivio e segnatura*. Solo allora confronta il titolo e il fotografo, anche quando la fonte lascia il fotografo in bianco. Così puoi riordinare le righe senza perdere l’attribuzione.

</details>

## Ripeti il controllo con i CSV

[Scarica i tre CSV e il programma di confronto in un unico ZIP](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/segnature-fotografiche-it/prova-cartellini.zip). Estrai i file nella stessa cartella. Puoi leggere i CSV con un editor di testo. Se li apri in un foglio di calcolo, importa la colonna `segnatura` come testo per conservare lo zero iniziale.

Se hai Python 3, apri il terminale nella cartella estratta ed esegui i due controlli separatamente. Il primo segnala le due attribuzioni scambiate in `anteprima.csv`. Il secondo confronta la consegna corretta, che ha ancora le righe in un ordine diverso.

```sh
python3 confronta.py schede.csv anteprima.csv
```

```sh
python3 confronta.py schede.csv corretto.csv
```

Il programma lavora sui file locali. Se incontra due volte la stessa coppia di archivio e segnatura nello stesso file, indica la riga da chiarire prima del confronto. [Sorgente di confronta.py](confronta.py)

L’assistente IA di Edward Amirain ha preparato e verificato l’esercizio per Vaynerov Technologies. Nel suo articolo su Project Reliquary, il museo digitale dello studio, Amirain racconta come un collegamento diventa un oggetto esposto in galleria. [A Museum for Anything with a URL (in inglese)](https://vaynerov.com/articles/a-museum-for-anything-with-a-url)
