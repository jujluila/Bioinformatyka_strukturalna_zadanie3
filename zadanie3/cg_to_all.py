import sys
from Bio.PDB import PDBParser, PDBIO, Superimposer

if len(sys.argv) >= 3:
    input_cg = sys.argv[1]
    output_rec = sys.argv[2]
else:
    input_cg = "430d_cg.pdb"
    output_rec = "430d_rec.pdb"

parser = PDBParser(QUIET=True)
struktura = parser.get_structure("RNA_CG", input_cg)

szablony = {
    "A": parser.get_structure("A", "templatesA.pdb"),
    "C": parser.get_structure("C", "templatesC.pdb"),
    "G": parser.get_structure("G", "templatesG.pdb"),
    "U": parser.get_structure("U", "templatesU.pdb")
}

sup = Superimposer()

# Przechodzimy przez każdy nukleotyd w strukturze gruboziarnistej
for model in struktura:
    for lancuch in model:
        # Zapisujemy starą listę reszt, żeby móc je bezpiecznie podmienić
        stare_reszty = list(lancuch)
        
        # Czyścimy łańcuch, żeby włożyć do niego odbudowane nukleotydy w dobrej kolejności
        for r in stare_reszty:
            lancuch.detach_child(r.id)

        for reszta_cg in stare_reszty:
            nazwa = reszta_cg.get_resname().strip()
            
            # Wybieramy odpowiedni szablon i robimy jego kopię, żeby nie popsuć oryginału
            szablon_struktura = szablony[nazwa]
            szablon_reszta = list(szablon_struktura.get_residues())[0].copy()
            
            # Nadajemy kopii taki sam numer (ID), jaki miała oryginalna reszta
            szablon_reszta.id = reszta_cg.id

            # Zbieramy pasujące atomy (te same nazwy w obu strukturach)
            atomy_cg = []
            atomy_szablon = []
            
            for atom in reszta_cg:
                nazwa_atomu = atom.get_name().strip()
                if nazwa_atomu in szablon_reszta:
                    atomy_cg.append(atom)
                    atomy_szablon.append(szablon_reszta[nazwa_atomu])

            # Dopasowujemy szablon do atomów gruboziarnistych i przesuwamy resztę atomów
            sup.set_atoms(atomy_cg, atomy_szablon)
            sup.apply(list(szablon_reszta.get_atoms()))

            # Wkładamy odbudowany nukleotyd z powrotem do łańcucha
            lancuch.add(szablon_reszta)

# Zapisujemy odbudowaną strukturę pełnoatomową
io = PDBIO()
io.set_structure(struktura)
io.save(output_rec)
print("Odbudowano strukturę i zapisano jako:", output_rec)