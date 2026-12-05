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

def main():

    plik_pdb = sys.argv[1]
    pdb_id = plik_pdb.split(".")[0]

    pdb_parser = PDB.PDBParser()
    struktura = pdb_parser.get_structure(pdb_id, plik_pdb)

    print(f"Wczytano strukture o identyfikatorze: {struktura.id} ")

    ca = wyciagnij_ca(struktura)
    liczba_ca = len(ca)
    print(f"Liczba atomow CA: {liczba_ca} ")

if __name__ == "__main__":
    main()
