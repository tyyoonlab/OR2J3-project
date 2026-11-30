#!/bin/sh


mkdir -p /PATH_TO_SAVE/NAME_dssp_results/

for pdbfile in /PATH_TO_SAVE/NAME_unrelaxed_rank1s/*.pdb ; do
	name=${pdbfile##*/}
	name1=${name%.*}
	mkdssp $pdbfile /PATH_TO_SAVE/NAME_dssp_results/"${name1}.cif"
done
