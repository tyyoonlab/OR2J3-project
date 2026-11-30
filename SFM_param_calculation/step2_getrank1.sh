#!/bin/sh

mkdir -p /PATH_TO_SAVE/NAME_unrelaxed_rank1s/

for rank1_pdb in /PATH_TO_SAVE/NAME_recycle6seed5/*/*_rank_001_*.pdb ; do
	pdbname=${rank1_pdb##*/}
	name1=${pdbname%%"_unrelaxed"*}
	echo $name1
	cp $rank1_pdb "/PATH_TO_SAVE/NAME_unrelaxed_rank1s/"$name1".pdb"
done

cp -r /PATH_TO_SAVE/NAME_unrelaxed_rank1s/ /PATH_TO_SAVE/NAME_unrelaxed_rank1s_ppm/
