# T5 — Badanie sygnałów CDMA

Sprawozdanie zespołu 53, WEiTI PW. Autorzy — Błażej Marczuk, Kacper Grębosz i Igor Reszka.

- [Sprawozdanie w PDF](Sprawozdanie_T5_zespol_53.pdf) i [źródło XeLaTeX](main.tex)
- [Brakujące pomiary, metadane i procedury](BRAKI_T5.md)
- [Instrukcja v1.5.0](instrukcja/) z [kartą pomiarową](instrukcja/karta_2.jpg) oraz [oryginalne zrzuty](LABT5/)

## Kompilacja

Polecenia należy uruchomić w katalogu `LAB_T5`. Pliki w `kadry/` i `wykresy/` są dołączone, więc do zbudowania PDF wystarczy XeLaTeX z pakietami języka polskiego i fontami Latin Modern oraz latexmk.

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error -jobname=Sprawozdanie_T5_zespol_53 main.tex
```

W Overleaf należy ustawić `LAB_T5/main.tex` jako dokument główny i wybrać XeLaTeX. Przy imporcie samej zawartości katalogu T5 dokumentem głównym jest `main.tex`. Bez latexmk uruchomić XeLaTeX co najmniej dwa razy, aż ustabilizują się odwołania. Plik wynikowy z domyślną nazwą będzie wtedy nosił nazwę `main.pdf`.

## Odtworzenie obliczeń i ilustracji

```sh
python -m pip install -r requirements.txt
python python/analiza_cdma.py
python python/kadry.py
```

Po regeneracji ponownie wykonać kompilację. Skrypt obliczeniowy czyta [osiem wierszy CSV](karta/ber_fer.csv), sortuje je według SIR i zapisuje tabelę, makra oraz wykres wektorowy w `wykresy/`. Liniowy stosunek mocy to 10 do potęgi SIR[dB]/10. Obydwie osie są logarytmiczne. Zerowy FER dla 80 kb/s pozostaje w tabeli i nie jest zastępowany dodatnią wartością na wykresie.

Szerokości 40, 200, 600 i 800 kHz są odczytami między minimami widma, a nie wynikiem pomiaru pasma 99% mocy. Ilorazy szerokości dają 5, 15 i 20 czipów na symbol. Różnica 3,98 dB wynika z porównania 200 i 80 kb/s przy wspólnej szybkości czipowej.

Skrypt `kadry.py` wycina prostokąty w oryginalnej rozdzielczości bez przeskalowania i retuszu. Współrzędne w skrypcie pozwalają powiązać każdy kadr z plikiem źródłowym. Wartość ok. 0,55 w 4.2 jest odczytem geometrycznym z diagramu (ok. 43 piksele od osi przy ok. 78 pikselach na jednostkę), a nie wynikiem porównania bitów.

## Zakres weryfikacji

Sprawdzono trzy strony instrukcji, 22 zrzuty, osiem wierszy pomiarów, wykres i skład 13 stron PDF z oryginalnymi grafikami. Wariant zmiany wyłącznie szybkości danych w 1.1b oraz wyłączenie synchronizacji nośnej w 5.2b omówiono teoretycznie. W 5.2 potwierdzono czytelny fragment ASCII w konfiguracji podstawowej. Ograniczenia pozostałych pomiarów opisuje [BRAKI_T5.md](BRAKI_T5.md).

[AUDYT_T5.md](AUDYT_T5.md) opisuje wcześniejszą wersję. W repozytorium nie ma slajdów wykładowych, modeli Simulinka, skryptów inicjalizacyjnych MATLAB ani pliku IQ. W bibliografii raportu podano instrukcję i źródła techniczne wykorzystane do sprawdzenia teorii.
