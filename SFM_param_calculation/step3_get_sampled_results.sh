#!/bin/bash

mkdir -p "/PATH_TO_SAVE/NAME_TMHonly_sample_500_DEPTH_res/"


for align in /PATH_TO_MSA/NAME_TMHonly_sample_500_DEPTH/*/ ; do
	n1="${align%/}"
	name="${n1##*/}"
	colabfold_batch --num-recycle 0 --num-models 1 --zip $align "/PATH_TO_SAVE/NAME_TMHonly_sample_500_DEPTH_res/$name/"
done
