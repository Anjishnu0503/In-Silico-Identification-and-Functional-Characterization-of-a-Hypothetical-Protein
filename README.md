# Project Title: In Silico Identification and Functional Characterization of Protein 1SED
#Project Overview
This project provides an automated computational pipeline for the in silico characterization of an unknown or hypothetical protein. By integrating sequence analysis, homology-based identification, and functional database retrieval, this pipeline transitions from raw FASTA data to high-confidence biological annotation.

# Research Pipeline
The pipeline follows a modular, continuous structure designed for reproducibility and accuracy:
1. Sequence Retrieval: The protein sequence (PDB ID: 1SED_A) was sourced from the NCBI Protein Database.

2. Sequence Quality & Basic Analysis: The FASTA sequence was parsed via Biopython. We calculated key physicochemical properties (Molecular Weight, pI, Instability Index) and composition metrics to establish structural profiles.

3. Sequence Filtering & Validation: Sequence integrity was verified to ensure suitability for downstream comparative analysis.

4. Homology Search (BLAST): A BLASTp search was executed against the non-redundant (nr) database to identify evolutionary homologs with high statistical significance.

5. Functional Annotation: Using the BLAST top hits, we utilized the UniProt REST API to retrieve manually curated functional descriptions, confirming the protein's identity and mechanism.

6. Biological Interpretation: The structural and homology data were synthesized to characterize the protein's biological role and relevance.

## Project Structure

The project follows a modular architecture, separating raw data, analysis logic, and output artifacts to ensure reproducibility and ease of maintenance.

```text
Functional_Sequence_Characterization/
├── data/
│   └── rcsb_pdb_1SED.fasta      # Source sequence
├── analysis/
│   ├── sequence_qc.py           # Physicochemical properties & QC script
│   └── homology_analysis.py     # BLAST search & UniProt annotation script
├── results/
│   ├── qc_summary.txt           # Generated sequence metrics
│   ├── blast_result.xml         # Raw BLAST homology output
│   └── functional_annotation.txt # Final biological characterization
└── README.md                    # Project documentation
```
# Key Findings
1. Protein Identity: DSR anti-defense 1

2. Biological Function: Acts as an anti-defense protein by counteracting host DSR2 (a defense-associated sirtuin) through competitive inhibition of its NADase activity.

3. Evidence: High-confidence homology confirmed by BLASTp and literature-backed functional validation via the UniProt Knowledgebase (PubMed: 36192536, 38538592, etc.).

# Tools & Dependencies
- Python 3.12+
- Biopython: (SeqIO, ProtParam, Entrez, NCBIWWW)
- Requests: Used for API communication with UniProt.
- BLAST+ (NCBI): Used for homology-based protein identification.

# Instructions for Presentation
To Run the Pipeline: Navigate to the analysis/ folder and execute python sequence_qc.py followed by python homology_analysis.py.
Output: Your results will be automatically organized into the results/ folder for your final report presentation.
