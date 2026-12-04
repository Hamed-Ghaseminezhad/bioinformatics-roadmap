from Bio import Entrez, SeqIO

Entrez.email = "hamedkious007@gmail.com"

handle = Entrez.efetch(db="protein", id="NP_000509.1", rettype="fasta", retmode="text")
record = SeqIO.read(handle, "fasta")
handle.close()

SeqIO.write(record, "01-sequences/data/human_hbb.fasta", "fasta")

print(record.id)
print(len(record.seq))
print(record.seq)
