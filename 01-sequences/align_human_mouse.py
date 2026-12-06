from Bio import SeqIO, Align
from Bio.Align import substitution_matrices

human = SeqIO.read("01-sequences/data/human_hbb.fasta", "fasta").seq
mouse = SeqIO.read("01-sequences/data/mouse_hbb.fasta", "fasta").seq

aligner = Align.PairwiseAligner()
aligner.mode = "global"
aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
aligner.open_gap_score = -10
aligner.extend_gap_score = -0.5

best = aligner.align(human, mouse)[0]
counts = best.counts()
percent_identity = 100 * counts.identities / len(human)

print(best)
print("Score:", best.score)
print("Identities:", counts.identities)
print("Percent identity:", round(percent_identity, 1))

with open("01-sequences/results/human_mouse_alignment.txt", "w") as f:
    f.write(str(best))
