# PTB T1 — sprawozdanie w LaTeX

Sprawozdanie uzupełniono z 37 zrzutów generatora oraz 30 zrzutów analizatora.
`main.tex` zawiera wyniki, obliczenia, komentarze i wnioski dla zadań 1–8.
Oryginalne pliki zachowano; ich przypisanie opisuje [MAPA_ZRZUTOW.md](MAPA_ZRZUTOW.md).

## Kompilacja
- Overleaf: pobierz repo przez Code → Download ZIP, wgraj projekt i wybierz **XeLaTeX**.
- Lokalnie z pełnym TeX Live: `latexmk -xelatex main.tex`.
- `karta/` — dwie strony oryginalnej karty zadań bezpośrednio za spisem treści, przed treścią sprawozdania.
- Pierwsza strona zawiera tytuł, autorów, dane ćwiczenia i klikalny spis treści.
- Data złożenia na stronie tytułowej pozostaje pusta do uzupełnienia.
- `ss/PTB_T1_Generator/` — 37 ekranów SMBV.
- `ss/PTB_T1_Analizator/` — 30 ekranów N9322C.

## Ograniczenia zapisanych pomiarów
1. Zadanie 1: brak osobnego odczytu czwartej harmonicznej przy 860 MHz.
2. Zadanie 3: okna wykresów zasłaniają wartości alpha i BT. Cztery szerokości pasma RRC są odczytane, ale nie przypisano im zgadywanych alpha.
3. Zadanie 5: generator pokazuje **MSK, Symbol Rate = 110 ksym/s**. MSK przenosi 1 bit/symbol, więc jest to 110 kb/s; nie jest to wymagane 440 kb/s. Czynnik 4 dotyczy zależności Rb = 4 * dewiacja. Ostatniego widma 243,4 kHz nie da się pewnie porównać przy założeniu zmiany wyłącznie BT.
4. Zadanie 7: są dwa kolejne odczyty ACPR; ekrany nie pokazują nazwy profilu. Nie wpisano bez dowodu, że jeden jest dla GSM, a drugi dla EDGE.
5. Przyporządkowania Off/Gray/Differential i części widm GSM/EDGE oparto na kolejności zapisów. Na A546 i A547 uśrednianie jest Off, mimo ustawionej liczby 5.

Nie ma fikcyjnych pomiarów ani pustych ramek. Braki opisano wprost w sprawozdaniu.
Jeśli są dodatkowe notatki z nastawami, można doprecyzować powyższe miejsca.

## Potwierdzony wynik zadania 6
256QAM, 750 ksym/s, RRC alpha=0,20: 6 Mb/s, pasmo OBW 815 kHz,
PAPR 6,75 dB. To rzeczywista konfiguracja z G032 i A565.
