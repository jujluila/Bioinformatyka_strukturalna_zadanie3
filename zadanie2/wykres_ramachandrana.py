from pathlib import Path
from Bio.PDB import PDBParser
import math
from Bio.PDB.vectors import calc_dihedral
from Bio.PDB.Polypeptide import is_aa
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
pdb_file = folder / "4YWO.pdb"

parser = PDBParser(QUIET=True)
structure = parser.get_structure("4YWO", pdb_file)

model = structure[0]
lancuch = model["A"]

reszty = list(lancuch.get_residues())

phi_katy = []
psi_katy = []

licznik = 0

for i in range(1, len(reszty) - 1):
    poprzednia_reszta = reszty[i-1]
    aktualna_reszta = reszty[i]
    nastepna_reszta = reszty[i+1]

    if not (is_aa(poprzednia_reszta) and
            is_aa(aktualna_reszta) and
            is_aa(nastepna_reszta)):
        continue

    if not all(atom in poprzednia_reszta for atom in ["C"]):
        continue

    if not all(atom in aktualna_reszta for atom in ["N", "CA", "C"]):
        continue

    if not all(atom in nastepna_reszta for atom in ["N"]):
        continue

    licznik += 1

    phi = calc_dihedral(
        poprzednia_reszta["C"].get_vector(),
        aktualna_reszta["N"].get_vector(),
        aktualna_reszta["CA"].get_vector(),
        aktualna_reszta["C"].get_vector()
    )

    psi = calc_dihedral(
        aktualna_reszta["N"].get_vector(),
        aktualna_reszta["CA"].get_vector(),
        aktualna_reszta["C"].get_vector(),
        nastepna_reszta["N"].get_vector()
    )


    phi = math.degrees(phi)
    psi = math.degrees(psi)

    phi_katy.append(phi)
    psi_katy.append(psi)

print("Liczba reszt w łańcuchu:", len(reszty))
print("Liczba reszt przechodzących warunki:", licznik)

print("Liczba obliczonych kątów:", len(phi_katy))

for i in range(min(10,len(phi_katy))):
    print(f"Reszta {i + 1}: phi = {phi_katy[i]:.2f}, psi = {psi_katy[i]:.2f}")


plt.figure(figsize=(8, 8))

plt.scatter(phi_katy, psi_katy, s=10)

plt.xlabel("Kąt phi (°)")
plt.ylabel("Kąt psi (°)")

plt.xlim(-180, 180)
plt.ylim(-180, 180)

plt.title("Wykres Ramachandrana dla białka 4YWO")

plt.grid(True)

plt.show()