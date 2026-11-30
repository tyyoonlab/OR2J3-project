#!/bin/sh

dssp_path="/PATH_TO_SAVE/NAME_dssp_results/NAME_dssp_assign.json"

mkdir -p /PATH_TO_MSA/NAME_TMHonly_sample_500_DEPTH/

for align in /PATH_TO_MSA/INPUTS/*.a3m ; do
	a3mname=${align##*/}
	name1=${a3mname%.*}
	python ./AF_Cluster/scripts/SampleMSA_TMH_nopad.py $name1 -i $align -o "/PATH_TO_MSA/NAME_TMHonly_sample_500_DEPTH/$name1/" --path_dssp $dssp_path  --size DEPTH --n_controls 500
done
