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

## Czy legalny ruch ratuje wieżę?

Tę samą linię związania można ustawić na zwykłej szachownicy. Ustaw białego króla na a1, białą wieżę na a2, czarną wieżę na a4 i czarnego króla na h8. Pozostałe pola są puste. Ruch białych.

**[Pobierz pozycję i warianty (PGN)](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/zwiazanie-wiezy-pl/wieza-na-a2.pgn)** i otwórz plik w programie szachowym. Przed odtworzeniem ruchów spróbuj przesunąć białą wieżę na b2, na a3 albo na a4. Które ruchy są legalne? Po którym czarne mogą od razu zbić białą wieżę z szachem?

<details>
<summary>Porównaj warianty na szachownicy 8 × 8</summary>

Na **b2** wieża odsłoniłaby własnego króla. Ten ruch jest niedozwolony.

Na **a3** wieża wciąż osłania króla, więc ruch jest legalny. Czarne mogą jednak zagrać **Wxa3+**. Białe tracą wieżę i muszą zejść królem z linii szacha. Mogą wybrać b1 albo b2.

Na **a4** biała wieża od razu bije czarną. Czarny król stoi na h8 i nie może jej odbić w następnym ruchu.

W polskim zapisie wieżę oznacza litera **W**, a w pliku PGN litera **R** (od angielskiego *rook*). Dlatego zapis **Wxa3+** zobaczysz w pliku jako **Rxa3+**.

</details>

Pozycję czterowymiarową ułożono specjalnie do karty pracy. Możesz także zagrać w Tesseract i przeczytać, jak studio sprawdza legalność ruchów. [Gra Tesseract](https://vaynerov.com/games/tesseract) · [Opis silnika Vaynerov Technologies](https://vaynerov.com/articles/chess-in-four-dimensions) · [Związanie w szachach klasycznych, podręcznik AZS](https://szachy.azs.pl/wp-content/uploads/2023/11/AZS_OdPionkaDoHetmana_KSIAZKA_Cz2_Siec.pdf#page=7)

Edward Amirain, założyciel Vaynerov Technologies. Materiał przygotowano z pomocą AI. [O studiu i założycielu](https://vaynerov.com/about#founder)
