# T5 — brakujące wyniki i metadane

## 1.1a — dane przed modulacją

Nie ma osobnego przebiegu ani widma wejścia modulatora. Składowa Q zawiera tylko część informacji o parze bitów. Potrzebny jest zapis z modelu `zad1.slx` lub powtórzenie próby.

- Ustawić `p.symbolRate=0.1e6`, `p.dataRate=0.02e6`, SF = 5 i kod Golda. Podłączyć oscyloskop i analizator widma przed QPSK. Dla źródła ramkowego zachować kolejność bitów i ustalić ich rzeczywisty okres na podstawie długości i czasu trwania ramki.
- Zapisać bity, czas ramki, częstotliwość próbkowania, sposób reprezentacji poziomów oraz zrzuty czasu i widma z osiami. Wstawić do 1.1a przed przebiegami QPSK.

## 1.1b — niezależna zmiana szybkości danych

Obie próby mają okres symbolu 50 µs. Do potwierdzenia wpływu samej szybkości danych trzeba ponownie uruchomić `zad1.slx`.

- Zachować Golda, `p.symbolRate=0.3e6` i `p.frameSize=1024`. Porównać `p.dataRate=0.02e6` i proponowane `0.03e6` (SF 15 i 10). Po każdej zmianie uruchomić inicjalizację, przeliczyć SF i rozmiar ramki czipowej. Sprawdzić okresy na wyjściach źródła i modulatora.
- Zachować wspólne ustawienia analizatora, zapisać częstotliwości minimów, przebiegi, widma i okno parametrów obu prób. W 1.1b rozszerzyć tabelę i porównać pomiar z prognozą.

## 2.1b — nastawy opóźnienia

Okna analizatorów zasłaniają blok. Widmo nie wyznacza jednoznacznie opóźnienia. Jeżeli zachowano oryginalną konfigurację, wystarczy otworzyć parametry `Delay` w gałęzi kodu odbiornika w `zad2.slx`.

- Zapisać `Delay length`, okres próbki, jednostkę i `Input processing`. W razie braku oryginalnych nastaw wykonać nową parę prób przy SF = 20, 400 kczip/s i 20 kBd. Ustawić `Columns as channels (frame based)`, porównać obejście bloku z opóźnieniem o jeden czip po sprawdzeniu liczby próbek na czip.
- Zapisać schemat, okno nastaw i nałożone widma wejścia i wyjścia dla obu prób w 2.1b. Nowej nastawy nie przypisywać dawnemu pomiarowi.

## 3.1 — liczebność próby FER

Karta zawiera osiem kompletnych wierszy, ale nie zawiera liczników ramek. Nie trzeba powtarzać pomiarów do sporządzenia charakterystyk. Do obliczenia niepewności potrzebne są oryginalne liczniki lub nowa seria.

- W logach `zad3.slx` odczytać liczbę ramek wysłanych i niezsynchronizowanych dla obu szybkości. Jeżeli potrzebna jest nowa seria, dla 80 i 200 kb/s przejść przez Gain 2,5, 2,0, 1,9, 1,8, 1,7, 1,6, 1,5 i 1,4. Zachować stałe parametry kanału i szybkość czipową, zerować liczniki przed każdą próbą i przyjąć tę samą liczbę ramek.
- Zapisać liczniki ramek i bitów, SIR, BER, FER i zrzut wskazań dla każdego punktu. Oryginalną liczebność dopisać pod tabelą w 3.1. Nową serię przedstawić osobno.

## 4.2 — rzeczywista liczba błędnych bitów

Konstelacja nie zachowuje kolejności symboli ani ich etykiet. Potrzebne jest powtórzenie `zad4.slx` z porównaniem bitowym, jeżeli nie zachowano strumieni.

- Przy tych samych kodach, mocach, ziarnach generatorów i czasie 5 s porównać wariant bez opóźnienia z blokiem z⁻² w gałęzi kodu nadajnika 2. Zachować pozostałe ustawienia modelu. Sprawdzić okres próbki bloku.
- Porównać bity nadajnika 1 z wyjściem demodulatora jego odbiornika. Wyrównać opóźnienie toru na podstawie znanego początku ramki, wykluczyć stan przejściowy i porównać wspólny zakres. Zapisać oba wektory, liczbę porównanych i błędnych bitów, BER, konstelacje w chwilach decyzji i zrzuty licznika. Umieścić wyniki po konstelacji w 4.2.

## 5.1 — długość nagrania IQ

Czas odtwarzania i Stop Time odbiornika nie potwierdzają 15 s rejestracji. Najpierw odczytać plik wskazany przez `Baseband File Reader`. Zsumować rzeczywiste liczby próbek zespolonych w jednym kanale, wyłączając dopełnienie ostatniej ramki, i podzielić przez częstotliwość próbkowania z metadanych. Sprawdzić ciągłość zapisu.

Jeśli pliku nie da się odzyskać, na stanowisku z ADALM-PLUTO uruchomić `zad5_tx.slx` z laboratoryjnymi nastawami radiowymi. W torze rejestracji wybrać 15 s, zapisać IQ i metadane, sprawdzić przepełnienia oraz czas N/fₛ. Zachować zrzuty modelu, parametrów radia, zapisu i wyniku obliczenia. W 5.1 podać N, fₛ i czas. Nowe nagranie wykorzystać też do próby odniesienia w 5.2.

## 5.2a — treść odebranej wiadomości

Widać skupiska i wskazanie położenia preambuły, ale okno diagnostyczne pokazuje ostrzeżenie zamiast tekstu. Jeśli nie ma pełnego dziennika, odtworzyć to samo IQ w `zad5_rx.slx` z czasem 15 s. Najpierw wykonać próbę podstawową, potem użyć `Comment Through` tylko dla `Coarse Frequency Compensation`. Pozostawić oba synchronizatory aktywne.

Wyczyścić dziennik przed każdą próbą. Zapisać diagramy 8, 9, 1 i 2, liczbę ważnych ramek, odbierany tekst i porównanie z nadaną wiadomością. Do 5.2a dodać zrzut aktywnych bloków i okna z tekstem lub informacją o braku detekcji.

## 5.2b — próba bez synchronizacji nośnej

Próba z wyłączonym `Symbol Synchronizer` kończy się przy T = 0 (4064 elementy przy limicie 2100). Konieczne jest ponowne uruchomienie `zad5_rx.slx`.

1. Przywrócić konfigurację podstawową, w tym `Coarse Frequency Compensation` i `Symbol Synchronizer`. Użyć tego samego pliku IQ, początku odczytu i czasu 15 s co w 5.2a.
2. Zastosować `Comment Through` wyłącznie do `Carrier Synchronizer`. Wyczyścić okna wynikowe, uruchomić model i sprawdzić czas końcowy.
3. Zapisać zrzut schematu, diagramy 9, 1, 2 i 3, przebieg korelacji, położenie preambuły, liczbę ważnych ramek, estymatę fazy oraz wynik ASCII w Diagnostic Viewer. Przy braku ramek zapisać stan detektora. Porównać z próbą podstawową i 5.2a w sekcji 5.2b przed analizą obrotu fazy.

## Strona tytułowa — daty

Karta i zrzuty nie podają wiarygodnej daty zajęć ani złożenia pracy. Symulacja nie jest potrzebna. Datę wykonania potwierdzić w ewidencji zajęć zespołu 53, a datę złożenia w potwierdzeniu LeOn. Po potwierdzeniu można je umieścić pod nazwiskami autorów. Nie są potrzebne zrzuty do sprawozdania.
