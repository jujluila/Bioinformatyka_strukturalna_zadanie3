import sys
from Bio.PDB import PDBParser, PDBIO

if len(sys.argv) >= 3:
    input_pdb = sys.argv[1]
    output_pdb = sys.argv[2]
else:
    input_pdb = "430d.pdb"
    output_pdb = "430d_cg.pdb"

szkielet = ["P", "C4"]
puryny = ["N9", "C2", "C6"]
pirymidyny = ["N1", "C2", "C4"]

parser = PDBParser(QUIET=True)
struktura = parser.get_structure("RNA", input_pdb)

for model in struktura:
    for lancuch in model:
        for reszta in list(lancuch):
            nazwa_reszty = reszta.get_resname().strip()
            if nazwa_reszty not in ["A", "G", "C", "U"]:
                lancuch.detach_child(reszta.id)
                continue
            for atom in list(reszta):
                nazwa_atomu = atom.get_name().strip()
                zostaw = False

                if nazwa_atomu in szkielet:
                    zostaw = True
                elif nazwa_reszty in ["A", "G"] and nazwa_atomu in puryny:
                    zostaw = True
                elif nazwa_reszty in ["C", "U"] and nazwa_atomu in pirymidyny:
                    zostaw = True

                if not zostaw:
                    reszta.detach_child(atom.id)

io = PDBIO()
io.set_structure(struktura)    
io.save(output_pdb)
print("plik zapisano do:", output_pdb)
