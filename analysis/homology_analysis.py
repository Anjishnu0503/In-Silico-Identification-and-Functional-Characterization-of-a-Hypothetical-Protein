#Performing BLAST search to find homologous sequences and functional annotation
from Bio.Blast import NCBIWWW
from Bio.Blast import NCBIXML
from Bio import SeqIO
import os
import re

file_path = r"E:\Coding\Python\Biopython\biopython projects\data\rcsb_pdb_1SED.fasta"
with open(file_path, "r") as f:
    record = SeqIO.read(f, "fasta")

import requests

# Performing BLAST search using NCBIWWW.qblast to find homologous sequences in the NCBI database
output_directory = r"E:\Coding\Python\Biopython\biopython projects\results"
result_handle = NCBIWWW.qblast(
    program = "blastp",
    database = "nr",
    sequence = str(record.seq)
)

with open (os.path.join(output_directory, "blast_result.xml"), "w") as b:
    b.write(result_handle.read())

print("blast performed successfully")

#Parse the BLAST results and extract relevant information such as top hits, E-values, and sequence identities
blast_record = NCBIXML.parse(open(os.path.join(output_directory, "blast_result.xml")))

for blast_record in blast_record:
    print("\n Top 5 BLAST hits:")
for alignment in blast_record.alignments[:5]:
    for hsp in alignment.hsps:
        print(f"Match: {alignment.title}")
        print(f"E-value: {hsp.expect}")
        print(f"identity: {hsp.identities}/{hsp.align_length}")
        print("-" * 40)

first_hit = blast_record.alignments[0]

match = None
match = re.search(r'\[(.*?)\]', first_hit.title)

if match:
    organism_name = match.group(1)
    print(f"searching organism name: {organism_name}")

    query = f"{organism_name}"
    url = f"https://rest.uniprot.org/uniprotkb/search?query={query}&format=json&size=1"

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data["results"]:
            protein = data['results'][0]
            print("\nUniProt Functional Annotation")
            print(f"protein name: {protein['proteinDescription']['recommendedName']['fullName']['value']}")
            print(f"Function: {protein['comments'][0]['texts'][0]['value']}")
        else:
            print("No direct UniProt entry found for the organism.")
    else:
        print("Error connecting UniProt API")