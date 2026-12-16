# PTB T5 — Badanie sygnałów CDMA

Sprawozdanie zespołu 53, przygotowane na podstawie karty v1.5.0 oraz zrzutów z katalogu `LABT5` (pierwotnie w repozytorium T3). Układ oparty na T2/T4.

## Kompilacja

W Overleaf zaimportuj całe repozytorium (lub ZIP), wybierz `main.tex` i XeLaTeX. Lokalnie: `latexmk -xelatex main.tex`.

## Obliczenia (Python)

Dane: `karta/ber_fer.csv`.
```bash
pip install -r requirements.txt
python python/analiza_cdma.py
```
Skrypt generuje `wykresy/ber_fer.pdf`, `wykresy/tab_ber_fer.tex` i `wykresy/obliczenia.tex` (SF, zysk rozpraszania, SIR). Pliki wynikowe są w repozytorium, więc do samej kompilacji Overleaf nie trzeba uruchamiać Pythona. Ostatni wiersz tabeli nie ma końcowego separatora, a `main.tex` zamyka go jawnie przed regułą `booktabs`, co usuwa błąd `Misplaced noalign`.

## Stan po audycie — 16.12.2026

- Sprawdzono tabelę BER/FER względem ręcznie wypełnionej karty pomiarowej.
- Skorygowano dwa błędy transkrypcji: SIR dla Gain 1,8 z `-6.953` na `-6.553 dB` oraz BER dla 80 kb/s i Gain 1,4 z `0.018` na `0.019`.
- Wygenerowano ponownie tabelę LaTeX i wykres BER/FER na podstawie poprawionego CSV.
- Raport uzupełniono o zrzut wariantu podstawowego odbiornika z tekstem widocznym w Diagnostic Viewer oraz doprecyzowano interpretację wpływu szumu.
- Naprawiono błąd generatora tabeli, który blokował kompilację przy końcowej regule tabeli; test składni PDFLaTeX przeszedł z zastępczymi obrazami. Pełnej kompilacji z właściwymi zrzutami i XeLaTeX nie potwierdzono.
- Szczegółowa lista statusów i brakujących dowodów znajduje się w [AUDYT_T5.md](AUDYT_T5.md).

## Przed oddaniem

1. **1.1a:** dodać przebieg i widmo surowych danych (obecne zrzuty pokazują symbole QPSK, kod rozpraszający i sygnał DSSS).
2. **1.1b:** wykonać udokumentowany wariant ze zmianą szybkości danych; obecne zrzuty dokumentują przede wszystkim zmianę szybkości czipowej.
3. **2.1b:** zapisać wartość opóźnienia i potwierdzić ustawienie bloku Delay: `Columns as channels (frame based)`.
4. **3.1:** jeżeli jest dostępna, dopisać liczbę ramek użytych do wyznaczenia FER.
5. **4.2:** porównać dane nadane i odebrane albo zapisać BER, aby rozstrzygnąć, czy przesunięcie kodu wywołało błędy bitowe.
6. **5.1:** odnaleźć plik 15-sekundowej rejestracji IQ/baseband; zrzut ustawienia Stop Time nie potwierdza zapisu pliku.
7. **5.2a:** potwierdzić odbiór tekstu/ramki po wyłączeniu Coarse Frequency Compensation.
8. **5.2b:** powtórzyć test z włączonym Symbol Synchronizer i wyłączonym wyłącznie Carrier Synchronizer. Obecny zrzut wyłącza niewłaściwy blok i kończy symulację błędem.
9. Uzupełnić daty oraz sprawdzić pełną kompilację PDF.

Nie należy powtarzać zadań 1.1c, 2.1a ani 4.1 — istnieją dla nich odpowiednie zrzuty i opis. Zadanie 3.1 ma komplet punktów pomiarowych dla obu przepływności; wymaga jedynie uzupełnienia metadanych, jeśli są dostępne.

Nie modyfikowano źródłowych repozytoriów T2, T3 ani T4.
