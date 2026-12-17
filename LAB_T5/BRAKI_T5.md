# T5 — ograniczenia pomiarów

## Rejestracja i odbiór radiowy

Nie ma oryginalnego nagrania `pluto.bb`. Czas pracy odbiornika nie potwierdza 15 sekund rejestracji. Do weryfikacji zadania 5.1 potrzebne są metadane pliku, liczba próbek zespolonych w kanale i czas obliczony z ich liczby oraz częstotliwości próbkowania.

W 5.2 zachował się początek odebranej wiadomości, w 5.2a położenie preambuły 158 i konstelacje. Brakuje pełnych porównań z nadaną wiadomością na tym nagraniu. Próba laboratoryjna 5.2b dotyczyła omyłkowo synchronizatora czasu. Porównanie trzech konfiguracji na tym samym rzeczywistym sygnale wymaga nagrania. W wariancie A należy pominąć jedynie kompensację zgrubną, w B jedynie synchronizator nośnej.

Dziewięć [prób programowych](wyniki/zad5/offline.csv), z których w sekcji 5.2b przedstawiono porównanie przy 37 Hz, wykorzystuje programowy nadajnik i rzeczywisty model odbiornika Simulinka. Te próby nie potwierdzają rejestracji z ADALM-PLUTO.

## Pochodzenie pozostałych pomiarów

Zadania 1–4 uzupełniono symulacjami. Indeks Walsha w 1.1c dobrano do zaobserwowanego przebiegu. Nowe nastawy opóźnienia w 2.1b i statystyki błędów w 4.2 dotyczą kopii modeli. W 3.1 liczby odrzuconych okien dla Gain = 2 pochodzą z osobnej symulacji. Na karcie zapisano FER bez liczników okien. Pełną serię kontrolną zawiera [control.csv](wyniki/zad3/control.csv).

## Daty

Brak potwierdzonej daty zajęć i złożenia pracy. Daty plików i symulacji nie pozwalają ich wyznaczyć.
