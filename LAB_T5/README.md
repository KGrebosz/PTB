# T5 — Badanie sygnałów CDMA

Sprawozdanie zespołu 53, WEiTI PW. Autorzy — Błażej Marczuk, Kacper Grębosz i Igor Reszka.

- [Sprawozdanie w PDF](Sprawozdanie_T5_zespol_53.pdf) i [źródło XeLaTeX](main.tex)
- [Brakujące pomiary, metadane i procedury](BRAKI_T5.md)
- [Instrukcja v1.5.0](instrukcja/) z [kartą pomiarową](instrukcja/karta_2.jpg) oraz [oryginalne zrzuty](LABT5/)

## Kompilacja

Polecenia należy uruchomić w katalogu `LAB_T5`. Pliki w `kadry/`, `wykresy/` i `wyniki/` są dołączone, więc do zbudowania PDF wystarczy XeLaTeX z pakietami języka polskiego i fontami Latin Modern oraz latexmk.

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

Skrypt `kadry.py` wycina prostokąty w oryginalnej rozdzielczości bez przeskalowania i retuszu. Współrzędne w skrypcie pozwalają powiązać każdy kadr z plikiem źródłowym.

## Uzupełnienia do skróconego raportu

W PDF zachowano wszystkie zrzuty z pierwotnego sprawozdania. Dodatkowe materiały z symulacji obejmują [widma dla czterech par szybkości](wyniki/zad1/rates.pdf), [schemat odbiornika](wyniki/zad2/tor.pdf), [widma dla czterech opóźnień](wyniki/zad2/delay.pdf), [16 prób BER i FER](wyniki/zad3/control.csv) oraz [widma i konstelacje obu prób 4.2](wyniki/zad4/users.pdf).

W 4.2 [zestawienie BER](wyniki/zad4/ber.csv) zawiera też niezależną kontrolę. Po pominięciu pierwszego okresu źródła wybrano jedno okno na okres. Przy stałym wyrównaniu o dwa bity wyznaczonym z preambuły próby odniesienia otrzymano 0 błędów bez opóźnienia i 11 082 po opóźnieniu na 44 200 porównanych bitów w każdej próbie. W PDF podano wynik dla okien zaakceptowanych przez detektor.

W 5.2b pokazano wariant bez synchronizatora nośnej dla 37 Hz. [Pełny zestaw konstelacji dla 37 Hz](wyniki/zad5/receiver.pdf) obejmuje także tor podstawowy i wariant A. [Tabela dziewięciu prób](wyniki/zad5/offline.csv) obejmuje odstrojenia 0, 37 i 350 Hz. Wszystkie te wyniki dotyczą kanału programowego.

## Symulacje kontrolne

Użyto MATLAB R2026b Update 3, Simulinka, Communications Toolbox, DSP System Toolbox i Signal Processing Toolbox w wersji 26.2. Do odtworzenia potrzebne są prywatne kopie modeli `zad1.slx` do `zad4.slx`, odpowiednich `zadN_init.m`, `zad5_rx.slx` i `plutoCDMA_init.m` w `.lokalne/modele/`. Identyfikatory bloków dotyczą wersji z laboratorium. Skrypty zmieniają modele w pamięci, po wykonaniu zamykają je bez zapisu. Inicjalizacja uruchamia się przy ładowaniu. Ponowne ustawianie parametrów przez InitFcn wyłączono na czas pomiarów.

Uruchamiać w osobnym procesie z PowerShella z katalogu LAB_T5. Inicjalizacja odbiornika czyści przestrzeń roboczą i zamyka okna. W tym środowisku ustawiono MW_MINGW64_LOC na katalog MinGW 15.2 i użyto GNU C17 dla kodu generowanego w zadaniu 5.

```powershell
$env:MW_MINGW64_LOC='C:\mingw64'
& 'C:/Program Files/MATLAB/R2026b/bin/matlab.exe' -wait -batch "addpath(fullfile(pwd,'matlab'));run_all" *> .lokalne/run.txt
if ($LASTEXITCODE) { throw 'Sprawdź .lokalne/run.txt' }
python python/pomiary.py
python python/kontrola.py
python python/zestawienia.py
python python/offline.py
```

Można wykonać podzbiór, np. `run_all([1 2 3 4 6])` oraz `run_all([5 7])`. Etap 6 drukuje schematy i odtwarza słowo Walsha, etap 7 eksportuje logi zadania 5 do formatu czytanego przez SciPy. Przed kompilacją PDF należy wykonać odpowiednie skrypty Pythona. Skrypty zastępują własne wyniki poprzednich uruchomień. Pliki MAT, syntetyczne BB, cache i dzienniki pozostają w `.lokalne/`. W repozytorium znajdują się tabele CSV, wykresy i wycinki schematów.

| Próba | Ustawienia i źródło wyniku |
|---|---|
| 1 | [Cztery pary szybkości](wyniki/zad1/rates.csv), 1024 indeksy na ramkę. Czasy próbkowania danych i kodu są odwrotnościami Rs i Rc. Welch na próbkach powtórzonych do 3 Rc. [Walsh](wyniki/zad1/walsh.csv) odtwarza wzór ze zrzutu. |
| 2 | [Delay](wyniki/zad2/delay.csv) przed mnożnikiem, 2,5 µs na czip, SF 20. Widma przy 5 Rc. |
| 3 | [Kontrola](wyniki/zad3/control.csv) po 5 s dla każdego Gain i obu przepływności. Kolumna frame_s podaje okres okna odbiornika. Kartę zachowano osobno. |
| 4 | [BER](wyniki/zad4/ber.csv) dla 0 i 2 czipów po 2,5 µs. Okno 36,3 ms, okres źródła 72,6 ms. Weryfikacja z preambuły i niezależnie ze stałym wyrównaniem odniesienia. |
| 5 | [Symulacja kanału](wyniki/zad5/offline.csv) dla 0, 37 i 350 Hz. Wariant 1 to pełny tor, 2 pomija korekcję zgrubną, 3 pomija pętlę nośnej. Okna 203,28 ms, próbki co 5 µs. |

Nadajnik programowy wytwarza `synthetic_*.bb` po 3 mln próbek, z nominalną częstotliwością środkową 2,3 GHz w metadanych. Wspólna realizacja AWGN z ziarnem 53, SNR 25 dB, faza 0,32 rad i opóźnienie 3 próbek. Model sprzętowy zad5_tx nie jest uruchamiany. W odbiorniku wyciszono wydruk w konsoli, znaki pobrano bezpośrednio z konwertera. Pliki `frames_Hz_wariant.csv` podają położenie maksimum korelacji w symbolach, ważność, fazę w radianach i błędy. Puste pola oznaczają odrzucenie okna. W modelu występuje ostrzeżenie o odczycie pamięci przed pierwszym zapisem w chwili zero. W statystykach odbiornika pozostawiono pierwsze okno.

[AUDYT_T5.md](AUDYT_T5.md) dotyczy wcześniejszej wersji. Aktualne ograniczenia opisuje [BRAKI_T5.md](BRAKI_T5.md).
