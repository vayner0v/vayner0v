# Czy związana wieża może się ruszyć?

Zadanie dla kółka szachowego. W czterowymiarowej grze Tesseract biała wieża zasłania własnego króla. Ruch na sąsiednie pole jednej małej planszy i ruch na odpowiadające mu pole kolejnej planszy mają różne skutki dla króla.

**[Pobierz kartę pracy do druku (PDF, 2 strony A4)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/zwiazanie-wiezy-pl/karta-pracy.pdf)**. Pierwsza strona jest dla grających. Druga zawiera rozwiązanie dla osoby prowadzącej.

## Ustawienie

Pole ma cztery współrzędne od 1 do 5. Pierwsze dwie, *x* i *y*, określają pole na małej planszy. Dwie ostatnie, *z* i *w*, wskazują planszę. Wieża porusza się wzdłuż jednej osi naraz i nie przeskakuje figur.

| Figura | Pole (x, y, z, w) |
| --- | --- |
| Biały król | (1, 1, 1, 1) |
| Biała wieża | (1, 1, 1, 2) |
| Czarna wieża | (1, 1, 1, 4) |
| Czarny król | (5, 5, 5, 5) |

Pozostałe pola są puste. Ruch białych. Rozpatrz każdy ruch białej wieży osobno. Które ruchy są legalne?

- **A.** Przejście na (2, 1, 1, 2).
- **B.** Przejście na (1, 1, 1, 3).
- **C.** Bicie czarnej wieży na (1, 1, 1, 4).

<details>
<summary>Sprawdź rozwiązanie</summary>

**B i C są legalne.** Czarna wieża zagraża białemu królowi wzdłuż osi *w*. Po ruchu A obie wieże mają różne współrzędne *x*, więc biała przestaje osłaniać króla. Po ruchu B wciąż stoi na linii ataku, o jedną planszę bliżej czarnej wieży. W ruchu C biała wieża mija puste pole i bije atakującą figurę.

Są to jedyne dwa legalne ruchy **białej wieży** w tej pozycji. W stronę *w* = 1 drogę zamyka własny król. Żeby dojść do *w* = 5, trzeba byłoby przeskoczyć czarną wieżę. Odejście wzdłuż innej osi odsłoniłoby króla.

</details>

Pozycję ułożono specjalnie do tej karty. Możesz także zagrać w Tesseract i przeczytać, jak studio sprawdza legalność ruchów. [Gra Tesseract](https://vaynerov.com/games/tesseract) · [Opis silnika Vaynerov Technologies](https://vaynerov.com/articles/chess-in-four-dimensions) · [Związanie w szachach klasycznych, podręcznik AZS](https://szachy.azs.pl/wp-content/uploads/2023/11/AZS_OdPionkaDoHetmana_KSIAZKA_Cz2_Siec.pdf#page=7)

Edward Amirain, założyciel Vaynerov Technologies. Materiał przygotowano z pomocą AI. [O studiu i założycielu](https://vaynerov.com/about#founder)
