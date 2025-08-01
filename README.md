# NCBI Data Retriever

A command-line Python tool to search and download sequence or project data from the NCBI database
for commonly used model organisms. It supports Genome, Transcriptome, Protein, Nucleotide, and Bioproject data types, with customizable file formats.

---

## Features

- Search GenBank and Bioproject entries using **Entrez API**
- Choose from 10 model organisms including *Homo sapiens*, *E. coli*, *M. tuberculosis*, etc.
- Supports different data types: Genome, Transcriptome, Protein, Nucleotide, Bioproject
- Download data in `.gb`, `.fasta`, or text summary formats
- Filter by publication/submission date
- Interactive prompts for controlled downloading

---

## Requirements

- Python 3.7+
- Biopython

Install requirements using:

```bash
pip install biopython

Or using a virtual environment (recommended):

python3 -m venv venv
source venv/bin/activate
pip install biopython


📧 Contact
Author: M Sakib Abdullah
Email: mohdsakib219@gmail.com
Feel free to contribute or suggest improvements!
