# In silico identification and functional characterization of target gene/protein using sequence analysis and homology based annotation
# Extracted a hypothetical sequence from NCBI database
from Bio.SeqUtils.ProtParam import ProteinAnalysis
from Bio.SeqUtils import gc_fraction
from Bio import SeqIO

# Defining the path of the FASTA file, this may vary as per users' system and file location
file_path = r"E:\Coding\Python\Biopython\biopython projects\data\rcsb_pdb_1SED.fasta"

# Read the FASTA file and extract the sequence
for record in SeqIO.parse(file_path, "fasta"):
    print(f"ID: {record.id}")
    print(f"sequence length: {len(record.seq)}")
    print(f"sequence: {record.seq}")
    print(f"description: {record.description}")
    print(f"amino acide composition: {record.seq.count('A')}, {record.seq.count('C')}, {record.seq.count('D')}, {record.seq.count('E')}, {record.seq.count('F')}, {record.seq.count('G')}, {record.seq.count('H')}, {record.seq.count('I')}, {record.seq.count('K')}, {record.seq.count('L')}, {record.seq.count('M')}, {record.seq.count('N')}, {record.seq.count('P')}, {record.seq.count('Q')}, {record.seq.count('R')}, {record.seq.count('S')}, {record.seq.count('T')}, {record.seq.count('V')}, {record.seq.count('W')}, {record.seq.count('Y')}")

# Protein Sequence analysis to be run to  udnerstand the properties of the protein sequence
# Analyse the protein sequence using ProteinAnalysis
file_path = r"E:\Coding\Python\Biopython\biopython projects\data\rcsb_pdb_1SED.fasta"
with open(file_path, "r") as f:
    record = SeqIO.read(f, "fasta")
analysed_seq = ProteinAnalysis(str(record.seq))
print(f"molecular weight: {analysed_seq.molecular_weight():.2f}")
print(f"isoelectric point: {analysed_seq.isoelectric_point():.2f}")
print(f"instability index: {analysed_seq.instability_index():.2f}")

gc_content = gc_fraction(record.seq) * 100
at = 100 - gc_content

print(f"GC Content: {gc_content:.2f}%")
print(f"AT content: {at:.2f}%")