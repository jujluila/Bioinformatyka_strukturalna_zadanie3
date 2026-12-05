# Bioinformatyka_strukturalna_zadanie3





## Zadanie 3 – Reprezentacja gruboziarnista i odbudowa struktury RNA

### Opis
Zadanie składa się z dwóch skryptów operujących na strukturze RNA **430D** (`430d.pdb`):
* `all_to_cg.py` – upraszcza strukturę pełnoatomową do modelu gruboziarnistego (zostawia tylko atomy `P`, `C4'` ze szkieletu oraz `N9, C2, C6` dla zasad A/G i `N1, C2, C4` dla zasad C/U).
* `cg_to_all.py` – odbudowuje pełną strukturę atomową na podstawie pliku uproszczonego oraz czterech wzorcowych szablonów nukleotydów umieszczonych w folderze `templates/` (`A.pdb`, `C.pdb`, `G.pdb`, `U.pdb`).

### Instalacja i wymagania
Do uruchomienia skryptów wymagany jest Python 3 oraz pakiet `biopython`:
```bash
pip install biopython
```
W katalogu ze skryptami musi znajdować się folder `templates` z plikami wzorcowymi dla poszczególnych zasad (`A.pdb`, `C.pdb`, `G.pdb`, `U.pdb`).

### Przykłady użycia

**1. Zamiana struktury pełnoatomowej na gruboziarnistą:**
* Dane wejściowe: `430d.pdb`
* Oczekiwany wynik: `430d_cg.pdb`
```bash
python all_to_cg.py --input 430d.pdb --output 430d_cg.pdb
# lub wariant pozycyjny:
python all_to_cg.py 430d.pdb 430d_cg.pdb
```

**2. Odbudowa struktury pełnoatomowej z gruboziarnistej:**
* Dane wejściowe: `430d_cg.pdb`
* Oczekiwany wynik: `430d_rec.pdb`
```bash
python cg_to_all.py --input 430d_cg.pdb --output 430d_rec.pdb
# lub wariant pozycyjny:
python cg_to_all.py 430d_cg.pdb 430d_rec.pdb
```

### Wizualizacja i wynik RMSD

Porównanie odbudowanej struktury (`430d_rec.pdb`) nałożonej na oryginał z bazy PDB (`430d.pdb`):

![Nałożenie struktur 430d i 430d_rec](TUTAJ_WPISZ_NAZWE_PLIKU_ZE_SCREENEM.png)

* **Odczytana wartość RMSD:** `TUTAJ_WPISZ_WARTOSC_RMSD` Å

**Dlaczego RMSD jest większe od 0.0?**
Odbudowana struktura nie pokrywa się idealnie z oryginałem, ponieważ do jej odtworzenia użyliśmy czterech „sztywnych” szablonów (po jednym wzorcu dla A, C, G i U). Każdy taki szablon ma z góry ustalone kąty i długości wiązań. W prawdziwej cząsteczce RNA atomy nie są aż tak sztywne, poszczególne nukleotydy lekko się wyginają i dopasowują do otoczenia (zwłaszcza pierścień cukrowy i grupa fosforanowa). Przez to, że dopasowujemy cały szablon tylko po 5 punktach, reszta atomów trafia w minimalnie inne miejsce niż w oryginalnej strukturze.
