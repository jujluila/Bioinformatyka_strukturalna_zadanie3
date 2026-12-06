# Bioinformatyka_strukturalna_zadanie3


## Zadanie 1 – Mapa kontaktów

### Opis
Zadanie składa się ze skryptu operującego na strukturze białka 4YWO (`4YWO.pdb`):
* `zad1_mapa_kontaktow.py` - wczytuje strukturę z pliku PDB, wyodrębnia atomy węgla alfa należące do standardowych reszt aminokwasowych (z pominięciem cząsteczek wody i ligandów), oblicza macierz odległości Euklidesowych między nimi, wyznacza mapę kontaktów dla progu odcięcia równego 8.0 oraz generuje wykres punktowy będący wizualizacją mapy kontaktów. 

### Instalacja i wymagania
Do uruchomienia skryptu wymagany jest Python 3 oraz pakiety `biopython`, `numpy` i `matplotlib`:
```bash
pip install biopython numpy matplotlib
```
W katalogu ze skryptem musi znajdować się plik ze strukturą białka (np. `4YWO.pdb`).

### Przykład użycia
* Dane wejściowe: `4YWO.pdb`
* Oczekiwany wynik: `4YWO_mapa_kontaktow.png` oraz podsumowanie liczby atomów C-alfa i wykrytych kontaktów w terminalu.
```bash
python3 zad1_mapa_kontaktow.py 4YWO.pdb
```

### Wizualizacja i interpretacja wyników
Wygenerowana mapa kontaktów dla struktury `4YWO.pdb` (próg odcięcia 8.0 Å, 444 atomy C-alfa):
![Mapa kontaktów 4YWO](zadanie1/4YWO_mapa_kontaktow.png)

* Liczba wykrytych kontaktów: 5048

**Co przedstawia wykres?**
Mapa kontaktów jest macierzą binarną o wymiarach 444 x 444, gdzie punkt oznacza parę aminokwasów znajdujących się w przestrzeni w odległości nie większej niż 8.0 Å:
* **Główna przekątna** odpowiada kontaktom reszt sąsiadujących ze sobą w sekwencji (wiązania peptydowe oraz lokalne elementy struktury drugorzędowej, takie jak alfa-helisy).
* **Linie równoległe i prostopadłe do przekątnej** wskazują na obecność równoległych i antyrównoległych beta-harmonijek.
* **Punkty oddalone od przekątnej** reprezentują kontakty dalekiego zasięgu pomiędzy resztami odległymi w sekwencji, które zbliżyły się do siebie w wyniku zwinięcia struktury trzeciorzędowej lub oddziaływań między łańcuchami kompleksu `4YWO`.

## Zadanie 2 - Wykres Ramachandrana

### Opis

Zadanie składa się ze skryptu operującego na strukturze białka 4YWO (4YWO.pdb):
* `wykres_ramachandrana.py` – wczytuje strukturę z pliku PDB z wykorzystaniem pakietu Biopython, wyodrębnia standardowe reszty aminokwasowe należące do łańcucha A, sprawdza obecność wymaganych atomów szkieletu polipeptydowego (N, CA, C), oblicza kąty dwuścienne phi (φ) i psi (ψ) dla kolejnych reszt za pomocą funkcji calc_dihedral, przelicza uzyskane wartości z radianów na stopnie oraz generuje wykres punktowy Ramachandrana.

### Instalacja i wymagania
Do uruchomienia skryptu wymagany jest Python 3 oraz pakiety `biopython` i `matplotlib`:
```bash
pip install biopython matplotlib
```
W katalogu ze skryptem musi znajdować się plik ze strukturą białka (np. `4YWO.pdb`).

### Przykład użycia
* Dane wejściowe: `4YWO.pdb`
* Oczekiwany wynik: wykres Ramachandrana wyświetlony w osobnym oknie oraz przykładowe wartości kątów dla pierwszych 10 reszt, dla których obliczono oba kąty
Uruchomienie z głownego katalogu repozytorium:
```bash
python3 zadanie2/wykres_ramachandrana.py
```

### Wizualizacja i interpretacja wyników
Wygenerowany wykres Ramachandrana dla struktury 4YWO.pdb (łańcuch A, 442 obliczone pary kątów φ i ψ).
![Wykres Ramachandrana 4YWO](zadanie2/wykres_ramachandrana.png)

Wykres Ramachandrana przedstawia zależność między kątami dwuściennymi phi (φ) i psi (ψ) szkieletu polipeptydowego:

* **Oś X (phi, φ)** – przedstawia kąt obrotu wokół wiązania między atomami N i Cα.
* **Oś Y (psi, ψ)** – przedstawia kąt obrotu wokół wiązania między atomami Cα i C.
* **Skupiska punktów** – wskazują na preferowane wartości kątów φ i ψ, charakterystyczne dla określonych konformacji łańcucha polipeptydowego, m.in. alfa-helis i beta-kartek.
* **Punkty poza głównymi skupiskami** – odpowiadają mniej typowym konformacjom reszt aminokwasowych.

Zakres obu osi wynosi od −180° do 180°. Każdy punkt na wykresie odpowiada jednej reszcie aminokwasowej, dla której udało się obliczyć oba kąty.

## Zadanie 3 – Reprezentacja gruboziarnista i odbudowa struktury RNA

### Opis
Zadanie składa się z dwóch skryptów operujących na strukturze RNA **430D** (`430D.pdb`):
* `all_to_cg.py` – upraszcza strukturę pełnoatomową do modelu gruboziarnistego (zostawia tylko atomy `P`, `C4'` ze szkieletu oraz `N9, C2, C6` dla zasad A/G i `N1, C2, C4` dla zasad C/U).
* `cg_to_all.py` – odbudowuje pełną strukturę atomową na podstawie pliku uproszczonego oraz czterech wzorcowych szablonów nukleotydów umieszczonych w tym samymvfolderze (`templatesA.pdb`, `templatesC.pdb`, `templatesG.pdb`, `templatesU.pdb`).

### Instalacja i wymagania
Do uruchomienia skryptów wymagany jest Python 3 oraz pakiet `biopython`:
```bash
pip install biopython
```
W katalogu ze skryptami muszą znajdować się pliki wzorcowe dla poszczególnych zasad (`templatesA.pdb`, `templatesC.pdb`, `templatesG.pdb`, `templatesU.pdb`).

### Przykłady użycia

**1. Zamiana struktury pełnoatomowej na gruboziarnistą:**
* Dane wejściowe: `430D.pdb`
* Oczekiwany wynik: `430d_cg.pdb`
```bash
python all_to_cg.py 430D.pdb 430d_cg.pdb
```

**2. Odbudowa struktury pełnoatomowej z gruboziarnistej:**
* Dane wejściowe: `430d_cg.pdb`
* Oczekiwany wynik: `430d_rec.pdb`
```bash
python cg_to_all.py 430d_cg.pdb 430d_rec.pdb
```

### Wizualizacja i wynik RMSD

Porównanie odbudowanej struktury (`430d_rec.pdb`) nałożonej na oryginał z bazy PDB (`430D.pdb`):

![Nałożenie struktur 430d i 430d_rec](zd_zad3_biostruct.jpeg)

* **Odczytana wartość RMSD:** `0,49` Å

**Dlaczego RMSD jest większe od 0.0?**
Odbudowana struktura nie pokrywa się idealnie z oryginałem, ponieważ do jej odtworzenia użyliśmy czterech „sztywnych” szablonów (po jednym wzorcu dla A, C, G i U). Każdy taki szablon ma z góry ustalone kąty i długości wiązań. W prawdziwej cząsteczce RNA atomy nie są aż tak sztywne, poszczególne nukleotydy lekko się wyginają i dopasowują do otoczenia (zwłaszcza pierścień cukrowy i grupa fosforanowa). Przez to, że dopasowujemy cały szablon tylko po 5 punktach, reszta atomów trafia w minimalnie inne miejsce niż w oryginalnej strukturze.
