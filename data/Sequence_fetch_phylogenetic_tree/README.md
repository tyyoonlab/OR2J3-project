# Sequence Collection and Phylogenetic Tree

This folder contains the sequence files and analysis materials used to generate the phylogenetic tree shown in Fig. 1A.

## Sequence collection

- `Human_seqs/`: Human olfactory receptor sequences and the code used to fetch them.
- `Mouse_seqs/`: Mouse olfactory receptor sequences and the code used to fetch them.

## Tree input

- `compile_ORseqs.ipynb`: Compiles the human, mouse, and consOR2 sequences for the phylogenetic tree.
- `OR_hm2cs.fasta`: Combined sequence file used to generate the tree.

## Tree output and MEGA files

- `OR_hm2cs_megaalign.newick`: Generated phylogenetic tree in Newick format.
- `OR_hm2cs_megaalign.mtsx` and other MEGA session files: MEGA files associated with the phylogenetic tree analysis.
