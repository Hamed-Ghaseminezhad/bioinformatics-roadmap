import time
from Bio import Entrez, SeqIO

Entrez.email = "hamedkious007@gmail.com"

accessions = {
    "human": "NP_000509.1",
    "chimp": "XP_508242",
    "mouse": "NP_032246.2",
    "cow": "NP_776342",
    "chicken": "NP_990820",
    "frog": "NP_988859",
    "zebrafish": "NP_001003431",
}

records = []
for name, acc in accessions.items():
    handle = Entrez.efetch(db="protein", id=acc, rettype="fasta", retmode="text")
    rec = SeqIO.read(handle, "fasta")
    handle.close()
    print(name, acc, len(rec.seq))
    rec.id = name
    rec.description = ""
    records.append(rec)
    time.sleep(0.5)

SeqIO.write(records, "01-sequences/data/hbb_7species.fasta", "fasta")

with open("01-sequences/data/accessions.tsv", "w") as f:
    f.write("name\taccession\n")
    for name, acc in accessions.items():
        f.write(f"{name}\t{acc}\n")
