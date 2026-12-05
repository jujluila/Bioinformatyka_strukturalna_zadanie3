import sys
from Bio import PDB
import numpy as np
import matplotlib.pyplot as plt

def wyciagnij_ca(struktura):

    atomy_ca = []
   
    for chain in struktura[0]:
        for residue in chain:
            if PDB.is_aa(residue) and "CA" in residue:
                atomy_ca.append(residue["CA"])

    return atomy_ca

def oblicz_macierz_odleglosci(ca):

    n = len(ca)
    macierz_odleglosci = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            macierz_odleglosci[i, j] = ca[i] - ca[j]

    return macierz_odleglosci

def oblicz_mape_kontaktow(macierz_odleglosci, prog = 8.0):

    n = macierz_odleglosci.shape[0]
    mapa_kontaktow = np.zeros((n, n), dtype=int)

    for i in range(n):
        for j in range(n):
            if macierz_odleglosci[i, j] <= prog:
                mapa_kontaktow[i, j] = 1
            else:
                mapa_kontaktow[i, j] = 0

    return mapa_kontaktow

def stworz_wykres(mapa_kontaktow, pdb_id):

    y, x = np.where(mapa_kontaktow == 1)

    plt.figure(figsize=(8, 8))

    plt.scatter(x, y, s=4, color="blue")

    plt.title(f"Mapa kontaktów dla struktury o id: {pdb_id}")
    plt.xlabel("Indeks reszty aminokwasowej")
    plt.ylabel("Indeks reszty aminokwasowej")

    plt.tight_layout()
    plt.savefig(f"{pdb_id}_mapa_kontaktow.png")
    plt.show()

def main():

    plik_pdb = sys.argv[1]
    pdb_id = plik_pdb.split(".")[0]

    pdb_parser = PDB.PDBParser()
    struktura = pdb_parser.get_structure(pdb_id, plik_pdb)

    print(f"Wczytano strukture o id: {struktura.id} ")

    ca = wyciagnij_ca(struktura)
    liczba_ca = len(ca)
    print(f"Liczba atomow CA: {liczba_ca} ")

    macierz_odleglosci = oblicz_macierz_odleglosci(ca)
    mapa_kontaktow = oblicz_mape_kontaktow(macierz_odleglosci)
    print(f"Liczba znalezionych kontaktow: {np.sum(mapa_kontaktow)}")

    stworz_wykres(mapa_kontaktow, pdb_id)
    print(f"Wygenerowano wykres w pliku: {pdb_id}_mapa_kontaktow.png")

if __name__ == "__main__":
    main()
