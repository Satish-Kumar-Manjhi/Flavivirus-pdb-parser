# Orthoflavivirus PDB Metadata Parser

A Python utility for extracting metadata from Orthoflavivirus protein structures downloaded from the RCSB Protein Data Bank (PDB).

This script parses structural files (.pdb or .ent) and generates a structured Excel dataset containing useful biological and structural information.

The tool is designed to help researchers quickly organize large collections of flavivirus protein structures for downstream computational analysis.

---

## Features

• Parses PDB structure files downloaded from RCSB  
• Extracts structural metadata automatically  
• Detects flaviviral proteins (Capsid, prM, Envelope, NS1–NS5)  
• Extracts experimental method and resolution  
• Calculates approximate residue range from ATOM records  
• Detects missing residues from REMARK records  
• Generates a structured Excel dataset

---

## Extracted Information

The script extracts the following information from each structure:

FILENAME  
FILEPATH  
HEADER  
DATE  
PDB CODE  
TITLE  
MOLECULE  
CHAIN  
ORGANISM SCIENTIFIC NAME  
ORGANISM TAXONOMY ID  
KEYWORDS  
EXPERIMENTAL METHOD  
AUTHOR  
RESOLUTION  
NUMBER OF RESIDUES  
MISSING RESIDUES  
PROTEIN TAGS

---

## Requirements

Python 3.8 or higher.

Install required libraries using:

pip install -r requirements.txt

Dependencies:

pandas  
openpyxl

---

## Usage

### 1. Download PDB structures

Download structures manually from the RCSB PDB website:

https://www.rcsb.org

Extract the downloaded files into a directory.

Example:

Orthoflavivirus_structures/

---

### 2. Set directory path in the script

Edit the script and specify the directory containing the PDB files:

directory = "Orthoflavivirus_structures"

---

### 3. Run the script

Execute the script using Python:

python parse_flavivirus_pdb.py

---

### 4. Output

The script generates an Excel file containing metadata for all processed structures.

Example output:

flavivirus_structure_metadata.xlsx

---

## Example Applications

This tool can be useful for:

• structural bioinformatics datasets  
• flavivirus protein analysis  
• automated PDB metadata extraction  
• preparing datasets for docking or molecular dynamics studies

---

## Author

Satish Kumar Manjhi
PhD Researcher  
Computational Biology Lab  
Dr. Raviprasad Aduri Lab

---

## License

This project is distributed for academic and research purposes.
