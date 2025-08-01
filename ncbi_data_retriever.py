from Bio import Entrez
import os
from datetime import datetime

Entrez.email = "mohdsakib219@gmail.com"

ORGANISMS = [
    "Saccharomyces cerevisiae",
    "Arabidopsis thaliana",
    "Mus musculus",
    "Caenorhabditis elegans",
    "Drosophila melanogaster",
    "Mycobacterium tuberculosis",
    "Danio rerio",
    "Plasmodium falciparum",
    "Escherichia coli",
    "Homo sapiens"
]

DATA_TYPES = ["Genome", "Transcriptome", "Protein", "Nucleotide", "Bioproject"]
FILE_FORMATS = {
    "Genome": ["gb"],
    "Transcriptome": ["gb"],
    "Protein": ["fasta", "gb"],
    "Nucleotide": ["fasta", "gb"],
    "Bioproject": ["summary"]
}

def fetch_data(organism, data_type, file_format, start_date, end_date):
    if data_type == "Genome":
        term = f'"{organism}"[Organism] AND (genome[Title] OR complete genome[Title]) AND ("{start_date}"[PDAT] : "{end_date}"[PDAT])'
        db = "nucleotide"
    elif data_type == "Transcriptome":
        term = f'"{organism}"[Organism] AND (transcriptome[Title] OR mRNA[Filter]) AND ("{start_date}"[PDAT] : "{end_date}"[PDAT])'
        db = "nucleotide"
    elif data_type == "Bioproject":
        term = f'"{organism}"[Organism] AND ("{start_date}"[PDAT] : "{end_date}"[PDAT])'
        db = "bioproject"
    else:
        term = f'"{organism}"[Organism] AND ("{start_date}"[PDAT] : "{end_date}"[PDAT])'
        db = data_type.lower()

    print(f"Searching for: {term}")
    
    handle = Entrez.esearch(db=db, term=term, retmax=100)
    record = Entrez.read(handle)
    
    total_count = int(record['Count'])
    id_list = record['IdList']

    print(f"Total files available: {total_count}")
    
    if not id_list:
        print(f"No data found for {organism} with {data_type} in the specified date range.")
        return

    for i, seq_id in enumerate(id_list, 1):
        try:
            if db == "bioproject":
                handle = Entrez.esummary(db=db, id=seq_id)
                summary = Entrez.read(handle)
                project_id = summary['DocumentSummarySet']['DocumentSummary'][0]['Project_ID']
                project_title = summary['DocumentSummarySet']['DocumentSummary'][0]['Project_Title']
                submission_date = summary['DocumentSummarySet']['DocumentSummary'][0]['Submission_Date']

                print(f"\nBioproject {i}:")
                print(f"Project ID: {project_id}")
                print(f"Project Title: {project_title}")
                print(f"Submission Date: {submission_date}")

            else:
                handle = Entrez.efetch(db=db, id=seq_id, rettype="gb", retmode="text")
                record = handle.read()
                accession = ""
                pub_date = ""
                for line in record.split('\n'):
                    if line.startswith("ACCESSION"):
                        accession = line.split()[1]
                    if line.startswith("  JOURNAL"):
                        pub_date = line.split()[-1]
                    if accession and pub_date:
                        break

                print(f"\nFile {i}:")
                print(f"Accession: {accession}")
                print(f"Publication Date: {pub_date}")
            
            download = input(f"Do you want to download this {'summary' if db == 'bioproject' else 'file'}? (yes/no): ").lower()
            if download == 'yes':
                if db == "bioproject":
                    file_name = f"{organism.replace(' ', '_')}_bioproject_{project_id}.txt"
                    with open(file_name, 'w') as f:
                        f.write(f"Project ID: {project_id}\n")
                        f.write(f"Project Title: {project_title}\n")
                        f.write(f"Submission Date: {submission_date}\n")
                else:
                    handle = Entrez.efetch(db=db, id=seq_id, rettype=file_format, retmode="text")
                    sequence = handle.read()
                    file_name = f"{organism.replace(' ', '_')}_{data_type}_{accession}.{file_format}"
                    with open(file_name, 'w') as f:
                        f.write(sequence)
                print(f"Saved data to {file_name}")
            else:
                print("Download skipped.")

            if i % 10 == 0 or i == len(id_list):
                continue_option = input("Do you want to continue to the next set of files? (yes/no): ").lower()
                if continue_option != 'yes':
                    break
        except Exception as e:
            print(f"An error occurred while processing {'bioproject' if db == 'bioproject' else 'file'} {i}: {str(e)}")
            continue

    print("Process complete.")

def main():
    print("Available organisms:")
    for i, org in enumerate(ORGANISMS, 1):
        print(f"{i}. {org}")
    
    while True:
        try:
            choice = int(input("Enter the number of the organism you want to search for: "))
            if 1 <= choice <= len(ORGANISMS):
                organism = ORGANISMS[choice - 1]
                break
            else:
                print("Invalid choice. Please enter a number from the list.")
        except ValueError:
            print("Please enter a valid number.")
    
    print("\nAvailable data types:")
    for i, dt in enumerate(DATA_TYPES, 1):
        print(f"{i}. {dt}")
    
    while True:
        try:
            choice = int(input("Enter the number of the data type you want to use: "))
            if 1 <= choice <= len(DATA_TYPES):
                data_type = DATA_TYPES[choice - 1]
                break
            else:
                print("Invalid choice. Please enter a number from the list.")
        except ValueError:
            print("Please enter a valid number.")
    
    print(f"\nAvailable file formats for {data_type}:")
    for i, fmt in enumerate(FILE_FORMATS[data_type], 1):
        print(f"{i}. {fmt}")
    
    while True:
        try:
            choice = int(input("Enter the number of the file format you want: "))
            if 1 <= choice <= len(FILE_FORMATS[data_type]):
                file_format = FILE_FORMATS[data_type][choice - 1]
                break
            else:
                print("Invalid choice. Please enter a number from the list.")
        except ValueError:
            print("Please enter a valid number.")
    
    start_date = "2000/01/01"
    end_date = "2025/01/01"
    
    fetch_data(organism, data_type, file_format, start_date, end_date)

if __name__ == "__main__":
    main()
          
