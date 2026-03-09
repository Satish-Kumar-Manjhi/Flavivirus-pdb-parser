##########################################
Author: Satish Kumar Manjhi
Lab: Dr. Raviprasad Aduri Lab
Project: Orthoflavivirus Structure Metadata Parser
Description:
Parse RCSB PDB structure files and generate
a structured Excel metadata sheet.
##########################################

import re
import pandas as pd
import os


def parse_pdb_content(content, file_name, file_path):

    data = {
        "FILENAME": file_name,
        "FILEPATH": file_path,
        "HEADER": "",
        "DATE": "",
        "CODE": "",
        "TITLE": "",
        "MOLECULE": "",
        "CHAIN": "",
        "ORGANISM_SCIENTIFIC": "",
        "ORGANISM_TAXID": "",
        "KEYWDS": "",
        "EXPDTA": "",
        "AUTHOR": "",
        "RESOLUTION": "",
        "NUMBER_OF_RESIDUES": "",
        "MISSING_RESIDUES": "",
        "TAGS": ""
    }

    patterns = {

        "HEADER": r"HEADER\s+(.+?)\s+(\d{2}-[A-Z]{3}-\d{2})\s+(\w{4})",
        "TITLE": r"TITLE\s+(.+)",
        "MOLECULE": r"MOLECULE:\s*(.+)",
        "CHAIN": r"CHAIN:\s*(.+)",
        "ORGANISM_SCIENTIFIC": r"ORGANISM_SCIENTIFIC:\s*(.+)",
        "ORGANISM_TAXID": r"ORGANISM_TAXID:\s*(\d+)",
        "KEYWDS": r"KEYWDS\s+(.+)",
        "EXPDTA": r"EXPDTA\s+(.+)",
        "AUTHOR": r"AUTHOR\s+(.+)"
    }

    # Resolution
    resolution = re.search(
        r"REMARK\s+2\s+RESOLUTION\.\s+(\d+\.?\d*)\s+ANGSTROMS", content)

    if resolution:
        data["RESOLUTION"] = resolution.group(1)

    # Residue range
    atom_lines = re.findall(
        r'^ATOM\s+\d+\s+\S+\s+\S+\s+A\s+(\d+)', content, re.MULTILINE)

    if atom_lines:
        residues = list(map(int, atom_lines))
        data["NUMBER_OF_RESIDUES"] = max(residues) - min(residues) + 1

    # Parse metadata
    for field, pattern in patterns.items():

        match = re.search(pattern, content)

        if match:

            if field == "HEADER":

                data["HEADER"] = match.group(1)
                data["DATE"] = match.group(2)
                data["CODE"] = match.group(3)

            else:

                data[field] = match.group(1)

    # Missing residues
    missing = re.findall(r"REMARK 465\s+([A-Z]{3}\s+A\s+\d+)", content)

    if missing:
        data["MISSING_RESIDUES"] = "; ".join(missing)

    # Flavivirus protein tagging
    tags = []

    keywords = {

        "Capsid": "capsid",
        "prM": "prM",
        "Envelope": "envelope",
        "NS1": "ns1",
        "NS2A": "ns2a",
        "NS2B": "ns2b",
        "NS3": "ns3",
        "NS4A": "ns4a",
        "NS4B": "ns4b",
        "NS5": "ns5"
    }

    for tag, key in keywords.items():

        if re.search(key, content, re.IGNORECASE):

            tags.append(tag)

    data["TAGS"] = "; ".join(tags)

    return data


def convert_to_excel(directory, output_excel):

    all_data = []

    for root, dirs, files in os.walk(directory):

        for file in files:

            if file.endswith(".pdb") or file.endswith(".ent"):

                path = os.path.join(root, file)

                try:

                    with open(path) as f:

                        content = f.read()

                        parsed = parse_pdb_content(content, file, path)

                        all_data.append(parsed)

                except Exception as e:

                    print("Error:", path, e)

    df = pd.DataFrame(all_data)

    df.to_excel(output_excel, index=False)

    print("Excel file created:", output_excel)


if __name__ == "__main__":

    directory = "example_pdb_files"

    output_excel = "flavivirus_structure_metadata.xlsx"

    convert_to_excel(directory, output_excel)