# PTB T2 — Badanie kanału propagacyjnego

Sprawozdanie zespołu 53 z pomiarów VNA, widma FM i propagacji impulsów UWB.
Numery w nawiasach przy podrozdziałach odpowiadają punktom karty pomiarowej.
Oscylogramy do punktów 2.1 i 2.2 to `PTB_T2/UWB/2_1.jpg` i `PTB_T2/UWB/2_2.png`.
Wykaz zadań jest dołączany z `instrukcja/image.png` oraz `instrukcja/image2.png`.

| Plik | Autor | Punkty z karty |
|---|---|---|
| `zadanie1.tex` | Kacper Grębosz | 1.1 A–B, 1.2 A–B, 2.1–2.2 |
| `zadanie2.tex` | Błażej Marczuk | 1.1 C–D |
| `zadanie3.tex` | Igor Reszka | 2.3–2.6 |

## Kompilacja

Lokalnie uruchom `latexmk -xelatex main.tex` z głównego katalogu repozytorium.
W Overleaf wgraj zawartość repozytorium, ustaw `main.tex` jako plik główny
i wybierz XeLaTeX. Gotowe wykresy i tabela statystyk są w `wykresy/`.

## Odtworzenie obliczeń

```sh
python -m pip install -r requirements.txt
python python/analiza_odleglosci.py
python python/analiza_vna.py
python python/analiza_uwb.py
```

- `analiza_odleglosci.py` odczytuje pary z `karta/odleglosc.csv` i tworzy wykres regresji mocy oraz porównanie z modelem wolnej przestrzeni.
- `analiza_vna.py` opracowuje sześć serii CSV z `PTB_T2/VNA/`. Zapisuje przebiegi, histogramy oraz tabelę z wartościami $K$ i odległościami Kołmogorowa–Smirnowa.
- `analiza_uwb.py` oblicza tłumienie, wyniki dla próbek materiałów i regresję amplitudy oraz tworzy wykres dla punktu 2.5. Oryginalne zdjęcia są w `PTB_T2/UWB/`.

## Przed oddaniem

Otwarte kwestie zebrano w [uwagi.md](uwagi.md). Obejmują ustawienia
pomiarów, sposób rejestracji śladów FM, szczegóły próby z otwarciem
okna i dopuszczalność obliczeń VNA w Pythonie.
