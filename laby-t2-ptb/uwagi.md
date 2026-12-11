# Uwagi do sprawozdania PTB T2

## Pytania do zespołu przed oddaniem

- [x] **1.1 A.** W sprawozdaniu opisano przemiatanie z maksymalną liczbą punktów pomiarowych.
- [x] **1.1 C–D.** Średni poziom transmisji wyrażono w dB na podstawie średniej $|S_{21}|^2$.
- [x] **2.2.** Podano orientacyjny odczyt z kursorów i opisano próbę z otwarciem okna.
- [x] **2.3.** Dla styropianu pozostawiono obserwację jakościową oraz odczyty amplitudy i tłumienie. Usunięto próg 50 ps i wynikające z niego ograniczenia.
- [x] **2.6.** Pionową polaryzację wskazano jako interpretację wyniku.
- [ ] **1.1 A.** Dokładna liczba punktów tego przemiatania pozostaje bez potwierdzenia.
- [ ] **1.2 A.** Czy zielony ślad zbierano od nowa po przestawieniu anteny, czy tryb Max Hold działał podczas jej przemieszczania? Czy zachował się opis położeń lub dodatkowe widma przy tej samej dewiacji?
- [ ] **2.2.** Czy po otwarciu okna druga paczka osłabła, zniknęła, czy nastąpiła inna zmiana? Czy jest rejestracja po otwarciu okna?
- Jaki był rzeczywisty rozstaw anten w 2.1 i gdzie stały względem okna w 2.2? Czy zachowały się dane próbkowe do dokładniejszego odczytu opóźnień?
- Gdzie znajdowała się krawędź płyty względem anten w 2.4 i jak ustawiono polaryzację anten w 2.6?
- Czy prowadzący dopuszcza opracowanie danych VNA z punktów 1.1 C–D w Pythonie, skoro wykaz wskazuje MATLAB?

## Wcześniejszy audyt

Stan sprawdzony 3 grudnia 2026 r. na podstawie commitu [`9713c24`](https://github.com/KGrebosz/laby-t2-ptb/commit/9713c2464ebdb9fa7359e15307df80b1b507109b). Zakres obejmuje zgodność z instrukcją v1.4 i wykazem zadań, interpretację pomiarów, kompletność oraz język. Poza zakresem były kod Pythona, rachunki i końcowy skład PDF.

### Przed oddaniem

- [ ] **2.2 — użyć właściwej rejestracji.** [Obecny opis](zadanie1.tex#L179) analizuje zdjęcie z 2.6 i podaje ok. 1,1 ns. Właściwe zdjęcie [`2_2.png`](PTB_T2/UWB/2_2.png) pokazuje przebieg przy 5 ns/działkę oraz odstęp kursorów 9,7 ns. Sprawdzić, czy kursory odpowiadają tym samym cechom obu impulsów. Na tej podstawie opisać opóźnienie i różnicę dróg. Odbicie od okna można wskazać jako hipotezę. Przypisanie mu konkretnej różnicy dróg (obecnie 2,5 m) wymaga geometrii stanowiska. Uaktualnić też wnioski w `main.tex` i uwagę w `README.md`. Zdjęcie bez płyty z 2.6 pozostawić przy opisie tego punktu i zachować odsyłacz do niego.
- [ ] **1.2 A — uzupełnić wpływ położenia anteny.** [Wykaz](instrukcja/image.png) wymaga porównania kształtu widma i poziomu sygnału po zmianie położenia odbiornika, dla obu dewiacji FM. [Obecny opis](zadanie1.tex#L61) porównuje głównie dewiacje, szerokości widm i wskazania markera. Jeśli położenia lub dodatkowe rejestracje są udokumentowane, zestawić porównywalne wyniki przy tej samej dewiacji. W przeciwnym razie wprost zaznaczyć ograniczenie danych. Dopisać, że przebieg modulujący był trójkątny. `Channel Power` to sugestia z karty. Obecne odczyty markera dotyczą poziomu w paśmie RBW wokół markera.
- [ ] **Dołączyć obie strony wykazu.** [`main.tex`](main.tex) szuka `karta/karta_1.jpg` i `karta/karta_2.jpg`, których brakuje. Wykorzystać istniejące [`instrukcja/image.png`](instrukcja/image.png) i [`instrukcja/image2.png`](instrukcja/image2.png). Uzupełnić pola tytułowe i potwierdzić zapis odległości 3,096 m na karcie przed zdjęciem oznaczenia „do potwierdzenia”. Datę ćwiczenia, datę oddania i prowadzącego uzupełnić na podstawie potwierdzonych danych. Karta w punktach 1.1 C–D wymienia MATLAB. Potwierdzić u prowadzącego, czy opracowanie w Pythonie jest dopuszczalne.

### Interpretacja i kompletność

- [ ] **2.3–2.6 — nazwać mierzoną wielkość.** Tłumienie wyznaczono ze stosunku napięć międzyszczytowych `PkPk`. Zmiana kształtu przebiegu, zwłaszcza dla betonu i przy pionowych szczelinach, ogranicza wnioskowanie o zmianie energii głównego impulsu. `L/l` opisuje wynik dla danej próbki, z udziałem jej powierzchni. Zachować to zastrzeżenie.
- [ ] **2.3 — ograniczyć wniosek o przenikalności.** Dopisać założenie o małej stratności i wyjaśnić, że dyspersja oraz zmiana kształtu impulsu ograniczają interpretację odczytanego opóźnienia. Dla styropianu ok. 50 ps to orientacyjny próg odczytu ze zdjęcia. Jeśli opóźnienie betonu ma wynikać z porównania stromych zboczy, zaznaczyć na wykresach, które zbocza porównano.
- [ ] **1.2 B i 2.1 — uzupełnić warunki.** W 1.2 B podać częstotliwość i brak modulacji zgodnie z wykonaną procedurą. W 2.1 podać odległość anten, jeśli jest potwierdzona. Karta przewiduje ok. 1,5 m.
- [ ] **2.4 i 2.6 — opisać geometrię.** W 2.4 doprecyzować położenia płyty, jeśli są udokumentowane, i czytelnie zestawić opóźnienia względem przebiegu bez płyty. W 2.6 wyjaśnić, czy pionowa polaryzacja była znana z ustawienia anten, czy sugerują ją wyniki. Zwięzły opis ustawień LOS i NLOS ułatwi też interpretację pomiarów VNA.

### Redakcja

- [ ] **2.1 i 2.3.** Sformułowania „Interpolując między sąsiednimi ekstremami…” i „Porównanie stromych zboczy…” brzmią precyzyjniej niż pozwala ocenić obecna dokumentacja. Zaznaczyć punkty odczytu albo opisać wynik wprost jako oszacowanie ze zdjęcia.
- [ ] **1.2 A.** Zamiast „Do oceny tego wpływu potrzebne byłyby…” wskazać wprost, jakiego porównania dostępne zrzuty nie pozwalają wykonać.
- [ ] **2.5 i 2.6.** Skrócić katalogi możliwych przyczyn, takie jak pole bliskie, odbicia i środki fazowe. Zostawić hipotezy najlepiej związane z konkretną obserwacją.
- [ ] **Liczby i wnioski.** Rozróżnić odpis wyświetlacza od wyniku przytaczanego w tekście. Zaokrąglić wartości we wnioskach i skrócić podsumowanie do głównych obserwacji i ograniczeń pomiaru.

W obecnym tekście warto zachować rozróżnienie `S21` i mocy źródła, ograniczenia interpretacji statystyki KS, rozróżnienie przebiegu na oscyloskopie i odpowiedzi kanału oraz model dwóch projekcji polaryzacji w 2.6. Przy założonych zgodnie spolaryzowanych antenach model daje ok. −6 dB dla 45°. Wykaz zadań nie wymaga dodatkowego liczenia pasma koherencji, rozrzutu opóźnień ani parametru dyfrakcji.
