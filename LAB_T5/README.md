# PTB T5 — Badanie sygnałów CDMA

Sprawozdanie zespołu 53, przygotowane na podstawie karty v1.5.0 oraz zrzutów z katalogu `LABT5` (pierwotnie w repozytorium T3). Układ oparty na T2/T4.

## Kompilacja
W Overleaf zaimportuj całe repozytorium (lub ZIP), wybierz `main.tex` i XeLaTeX. Lokalnie: `latexmk -xelatex main.tex`.

## Obliczenia (Python)
Dane: `karta/ber_fer.csv` (kolumna uwagi oznacza odczyty wymagające weryfikacji).
```bash
pip install -r requirements.txt
python python/analiza_cdma.py
```
Skrypt generuje `wykresy/ber_fer.pdf`, `wykresy/tab_ber_fer.tex` i `wykresy/obliczenia.tex` (SF, zysk rozpraszania, SIR). Pliki wynikowe są w repozytorium, więc do samej kompilacji Overleaf nie trzeba uruchamiać Pythona. Skrypt uruchomiono i sprawdzono wykresy; nie weryfikowano pełnej kompilacji raportu.

## Przed oddaniem
- Uzupełnić datę ćwiczenia i złożenia.
- Zweryfikować oznaczone gwiazdką odczyty z `instrukcja/karta_2.jpg` (SIR dla Gain 1,8; BER dla Gain 1,4; FER dla Gain 1,9).
- Zad. 1.1: brak oddzielnego przebiegu surowych bitów i udokumentowanej zmiany samej szybkości danych.
- Zad. 4.2: potwierdzić, czy były błędy bitów (brak licznika BER/porównania danych).
- Zad. 5.2a: potwierdzić poprawność odzyskanego ASCII po wyłączeniu Coarse Frequency Compensation.
- Zad. 5.2b: powtórzyć z wyłączonym **Carrier Synchronizer**, nie Symbol Synchronizer. Zrzut nazwany `comment_b` pokazuje wyłączenie niewłaściwego bloku i błąd rozmiaru tablicy.
- Sprawdzić skompilowany PDF, w szczególności czytelność wielookienkowych zrzutów. Kompilacji całego projektu nie zweryfikowano.

Nie modyfikowano źródłowych repozytoriów T2, T3 ani T4.
