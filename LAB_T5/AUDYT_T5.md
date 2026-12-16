# Audyt PTB T5 — Badanie sygnałów CDMA

**Data audytu:** 16.12.2026  
**Podstawa:** karta laboratoryjna T5 v1.5.0 (trzy strony w `instrukcja/karta_1.jpg`–`karta_3.jpg`), źródła LaTeX/CSV/Python i zrzuty ekranu w `LAB_T5/LABT5/`. W części teoretycznej porównano raport z materiałami wykładowymi PTB CDMA 26Z, w szczególności zależnościami dla $G_p$, $E_b/I_0$ i korelacji kodów (slajdy 15–20).

## Zmiany wykonane w tej gałęzi

1. Poprawiono dwa błędy przepisywania z ręcznej tabeli w zadaniu 3.1:
   - Gain 1,8: SIR `-6.953 dB` → `-6.553 dB`.
   - Gain 1,4: BER dla 80 kb/s `0.018` → `0.019`.
2. Wartości FER dla Gain 1,9 (`0.0196` i `0.147`) są zgodne z odczytem karty; usunięto niepotrzebne oznaczenia gwiazdką.
3. Ponownie wygenerowano `wykresy/tab_ber_fer.tex` i `wykresy/ber_fer.pdf` z poprawionego CSV.
4. Doprecyzowano w raporcie interpretację wpływu niższej szybkości danych i szumu szerokopasmowego.
5. Dodano do raportu zrzut `5_2_wszytko.png`, na którym w Diagnostic Viewer widoczny jest tekst zaczynający się od „Lorem ipsum”. Jest to jakościowa przesłanka działania wariantu podstawowego; brak niezależnego porównania całego payloadu z danymi nadanymi.
6. Naprawiono generator tabeli LaTeX: ostatni wiersz nie ma już końcowego separatora, a `main.tex` jawnie zamyka go przed regułą `booktabs`. Usuwa to błąd `Misplaced noalign`.

## Status zadań według dowodów w repozytorium

| Punkt | Status | Dowód / brak |
|---|---|---|
| 1.1a | Częściowo | Widoczne symbole QPSK, sekwencja rozpraszająca i DSSS w czasie oraz widma. Brakuje osobnego przebiegu surowych danych. |
| 1.1b | Częściowo | Zrzut parametrów pokazuje `symbolRate=0.3e6`, `dataRate=0.02e6`, $SF=15$; porównanie widm wskazuje większe pasmo. Nie udokumentowano osobnego wariantu zmiany szybkości danych. |
| 1.1c | Wykonane | Zrzut generatora Walsha, przebieg i widmo; porównanie z Goldem opisane. |
| 2.1a | Wykonane | Widma sygnału rozproszonego i skupionego. |
| 2.1b | Częściowo | Są widma przed i po opóźnieniu. Wartość opóźnienia i ustawienie `Columns as channels (frame based)` nie są czytelnie udokumentowane. |
| 3.1 | Wykonane, z ograniczeniem | Są 8 wartości Gain i wyniki BER/FER dla 80 oraz 200 kb/s. Nie zapisano liczby ramek w próbie, więc FER=0 oznacza zero zaobserwowanych błędów w tej próbie, a nie zerowe prawdopodobieństwo błędu. |
| 4.1 | Wykonane | Widma i konstelacje obu nadajników oraz sygnału przed/po skupieniu. |
| 4.2 | Częściowo | Zrzut pokazuje opóźnienie (z^{-2}) i zmianę konstelacji. Nie ma porównania bitów nadanych i odebranych ani pomiaru BER; nie można rozstrzygnąć, czy wystąpiły błędy bitowe. |
| 5.1 | Niepotwierdzone | Zrzut odbiornika pokazuje Stop Time 15 s i czas około 14,839 s. W repozytorium nie ma pliku z próbkami IQ/baseband. |
| 5.2 — wariant podstawowy | Częściowo potwierdzone | Zrzuty pokazują działający tor do ok. 14,839 s; w `5_2_wszytko.png` widoczny jest tekst w Diagnostic Viewer. Brak niezależnego porównania payloadu. |
| 5.2a | Częściowo | `5_2_comment_a.png` pokazuje wyłączony Coarse Frequency Compensation i zakończenie symulacji. Nie pokazuje jednoznacznego potwierdzenia poprawnego tekstu/ramki. |
| 5.2b | Niewykonane zgodnie z instrukcją | `5_2_comment_b.png` pokazuje wyłączony Symbol Synchronizer, a nie Carrier Synchronizer. Symulacja zatrzymuje się przy (T=0) z błędem rozmiaru tablicy (4064 przy limicie 2100). |

## Obliczenia sprawdzone

- (SF=B_r/B_k): z odczytów pierwszych minimów widma uzyskano odpowiednio około 5, 15 i 20.
- (G_p[mathrm{dB}]=10log_{10}(SF)): dla (SF=15), (11.76,mathrm{dB}).
- Dla porównania (80) i (200) kb/s przy stałej szybkości czipowej: (SF_{80}/SF_{200}=200/80=2.5), różnica zysku (10log_{10}(2.5)=3.98,mathrm{dB}).
- SIR z karty zapisano w dB; skrypt przelicza go na wartość liniową (10^{SIR_{dB}/10}) przed naniesieniem na logarytmiczną oś X. FER=0 pozostaje w tabeli, ale nie jest rysowany na osi logarytmicznej.

## Czego nie da się zrobić bez nowych danych/pomiarów

- Nie można odtworzyć surowego przebiegu danych z istniejących zrzutów.
- Nie można potwierdzić wpływu zmiany szybkości danych w 1.1b bez odpowiedniego pomiaru.
- Nie można wyznaczyć BER dla 4.2 z samych konstelacji.
- Nie można zweryfikować 15-sekundowego pliku z zadania 5.1, jeśli nie ma go w repozytorium lub na komputerze.
- Nie można zastąpić testu 5.2b z wyłączonym Carrier Synchronizer zrzutem, na którym wyłączono Symbol Synchronizer.

## Następne kroki

1. Uzupełnić 1.1a/1.1b, jeśli prowadzący wymaga pełnego przebiegu tych eksperymentów.
2. Dodać do 2.1b wartość opóźnienia i ustawienie bloku Delay.
3. Dla 4.2 wykonać porównanie bitowe lub BER.
4. Odnaleźć zapis IQ/baseband z 5.1.
5. Dla 5.2a zapisać odebrany tekst/ramkę; dla 5.2b wyłączyć tylko Carrier Synchronizer.
6. Uzupełnić daty i skompilować kompletny PDF.

**Test kompilacji:** lokalny test składni PDFLaTeX zakończył się powodzeniem przy zastępczych obrazach (właściwe zrzuty nie były dołączone do środowiska testowego). XeLaTeX nie został potwierdzony, ponieważ środowisko lokalne nie miało dostępnej rodziny fontów Latin Modern OTF. Pełna kompilacja z właściwymi zrzutami nadal wymaga sprawdzenia.

Raport nie jest jeszcze gotowy do oddania, dopóki nie zostaną wykonane brakujące pomiary i sprawdzona pełna kompilacja.
