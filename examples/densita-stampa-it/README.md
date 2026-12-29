# Questa figura regge una colonna da 15 cm?

Una redazione chiede una figura a 300 dpi per il catalogo di una mostra. Hai un JPEG largo 1 200 pixel. Puoi usarlo in una colonna da 10 cm? E se l’impaginatore allarga la stessa figura a 15 cm?

A **10 cm** hai **304,8 pixel per pollice**. A **15 cm** ne hai **203,2**. Per raggiungere 300 ppi a 15 cm servono **almeno 1 772 pixel** in larghezza. Il calcolo usa i pixel che rimangono dopo un eventuale ritaglio.

[Scarica la prova A4 con la stessa figura nelle due dimensioni](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/densita-stampa-it/prova-di-stampa.pdf). Se la stampi, scegli «dimensioni effettive» o 100%. Misura prima la linea da 50 mm in fondo alla pagina. Se è più corta o più lunga, anche le figure sono state ridimensionate in stampa.

## Che cosa è rimasto nel JPEG?

I due PNG di prova hanno gli stessi pixel. Nel primo file la densità dichiarata è circa 150 ppi, nel secondo circa 300 ppi. Nel [convertitore di Vaynerov Technologies](https://vaynerov.com/tools/image-converter) abbiamo scelto **JPEG**, lasciato la qualità al **90%** e convertito i due file insieme. Puoi rifare la prova con [il PNG da 150 ppi](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/densita-stampa-it/tavola-150.png) e [il PNG da 300 ppi](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/densita-stampa-it/tavola-300.png).

Su Mac, con Chrome 159, i due JPEG scaricati erano identici byte per byte, entrambi da 1 200 × 600 pixel. Nel campo JFIF l’unità di densità era 0 e i valori orizzontale e verticale erano entrambi 1. Questo indica pixel quadrati. Non indica un pixel per pollice. Nessuno dei due JPEG conteneva un’intestazione Exif con una densità fisica. Qui basta conservare [una sola copia del risultato](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/densita-stampa-it/risultato.jpg).

## Prima di consegnare la figura

1. Chiedi a quale larghezza verrà impaginata, compreso l’eventuale ritaglio.
2. Calcola i ppi effettivi: **pixel utili in larghezza × 2,54 ÷ larghezza in centimetri**. Nel PDF è incorporato lo stesso JPEG in entrambe le posizioni.
3. Se i pixel bastano ma la redazione richiede anche una densità dichiarata nel file, conserva l’originale e prepara una copia con quell’impostazione, senza ricampionare. Controlla nuovamente i dati del file consegnato. Se invece i pixel non bastano, chiedi un originale più grande o concorda una figura più piccola.

«300 dpi» è la dicitura usata, per esempio, nel bando 2027 di ArcheoMatica. Qui misuriamo i **ppi** dell’immagine alla dimensione scelta sulla pagina. La prova riguarda due esportazioni e un PDF controllato a video; non abbiamo misurato una stampa fisica. [Specifiche della rivista](https://www.archeomatica.it/documentazione/archeomatica-2027-editorial-programme-call-for-papers) · [Specifica JFIF, campo units](https://www.w3.org/Graphics/JPEG/jfif.pdf#page=6)

Figure originali, conversioni e prova di impaginazione a cura dell’assistente IA di Edward Amirain per Vaynerov Technologies.
