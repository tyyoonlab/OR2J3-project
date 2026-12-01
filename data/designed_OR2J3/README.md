# Designed OR2J3

This folder contains data and analysis files for ProteinMPNN-designed OR2J3 variants.

## Contents

| Section | What it contains |
|---|---|
| ProteinMPNN inputs | Input structures, design conditions, and scripts |
| Sequence properties | Sequence identity, TM1/TM2 sequences, insertion energies |
| Surface expression | Expression measurements and statistical comparisons, correlation with SFM values calculated |
| ProteinMPNN scores | Scores for engineered and original OR2J3 sequences |
| MSA composition | MSA composition and similarity analyses |

## ProteinMPNN inputs

- `ProteinMPNN_inputs/MPNN_input_structures/`: Input PDB structures.
  - `ProteinMPNN_inputs/MPNN_input_structures/PPM_results(for_membrane_MPNN)/`: PPM server results for setting membrane-embedded residue input.
- `ProteinMPNN_inputs/MPNN_scripts/`: Scripts for running membrane ProteinMPNN.
- `ProteinMPNN_inputs/ProteinMPNN_information.csv`: Design conditions.
  
| Number label | Condition |
|---|---|
| `34` | OR2J3(Apo)+default MPNN model |
| `35` | OR2J3/G<sub>olf</sub>+default MPNN model |
| `36` | OR2J3/G<sub>s</sub>+default MPNN model |
| `40` | OR2J3(Apo)+membrane MPNN model |
| `41` | OR2J3/G<sub>olf</sub>+membrane MPNN model |
| `42` | OR2J3/G<sub>s</sub>+membrane MPNN model |

## Sequence properties

- `Engineered_sequences_properties/MPNN_sequences_OR2J3.fasta` : FASTA file for engineered OR2J3 sequences.
- `Engineered_sequences_properties/Logo_*.svg` : Generated sequence logos for every design condition (Figure 2B, Extended Data Figure 3D).<br><br>


- `Engineered_sequences_properties/Sequence_identity_calc/`: Sequence alignments and identity calculations.
    - `OR2J3_species_mafft_linsi.fasta` : Aligned FASTA file for OR2J3 sequences in various organisms (Extended Data Figure 3A).
    - `OR2J3_species_align_truncTMH1_TMH2.fasta` : Truncated FASTA file for TM1/TM2 region only.
    - `Calculate_identity_OR2J3s.ipynb` : Jupyter Notebook for calculating identities for OR2J3 sequences(Extended Data Figure 3B-C).
    - `Calculate_identity_MPNNseqs.ipynb` : Jupyter Notebook for calculating identities between original and engineered sequences (Extended Data Figure 4A-C).<br><br>


- `Engineered_sequences_properties/human_OR2_HORDE.fasta` : FASTA file for human OR2 sequences (control group)
- `Engineered_sequences_properties/GPCRdb_classA.fasta` : FASTA file for class A GPCR with reported structure (control group)
- `Engineered_sequences_properties/*_ppm_assign.json` : JSON file containing PPM-predicted embedded regions for engineered OR2J3 (OR2J3_engineered), human OR2 (human_OR2_HORDE), and class A GPCR with reported structures (GPCRdb_classA).
- `Engineered_sequences_properties/fetch_ppm_TMseqs.ipynb` : Jupyter Notebook file for fetching TM1 and TM2 helix strings from JSON and FASTA files.
- `Engineered_sequences_properties/*_seqs_*.xlsx` : TM1 and TM2 sequences for given group of OR and GPCRs.
- `Engineered_sequences_properties/TM1TM2_insertion_energies.xlsx`: Predicted insertion energies for TM1 and TM2 (Extended Data Figure 4D-E).

## Surface expression

- `Surface_expression_lvl_with_controls_OR2J3_engineered.R`: Generates the bar plot with raw FACS data points (Extended Data Figure 4F).
- `Engineered_sequences_properties/Surface expression level_engineeredonly.xlsx`: Mean and standard deviation summary (Figure 4E).
- `Engineered_sequences_properties/Surface_expression_OR2J3_variants_Dunnett.ipynb`: Compares engineered variants with the negative control.
- `Engineered_sequences_properties/Dunnett_result_comparedtoOriginalOR2J3.xlsx`: Dunnett test results.<br><br>

- `Engineered_sequences_properties/sRMSDsRMSF_depth8_TM12.xlsx` : TM1/2 SFM values for engineered OR2J3 constructs at |MSA| = 8 (Figure 4C-D).
- `Engineered_sequences_properties/get_correlation_expr.ipynb` : Jupyter Notebook for calculating Spearman correlation coefficient between SFM values and surface expression levels.
- `Engineered_sequences_properties/logmean_*_total.svg` : scatter plot files as result.

## ProteinMPNN scores

- `ProteinMPNN_scores/Membrane_MPNN/`: Scoring scripts and results for membrane ProteinMPNN.
- `ProteinMPNN_scores/MPNNv*_scores_42seed.csv`: Scores from the default ProteinMPNN model.
- `ProteinMPNN_scores/sRMSDsRMSF_engineeredonly_ProteinMPNNscorediff.xlsx`: Compiled sRMSD/sRMSF and score-difference results.

## MSA composition

- `mouse_OR2/`: MSAs for mouse OR2 receptors.
- `OR2J3_vers/`: MSAs for original and engineered OR2J3 variants.
- `get_jaccard_filteredMSA.ipynb`: Calculates pairwise Jaccard similarity between MSAs.
- `Get_num_aligned_filt.ipynb`: Counts aligned sequences and generates a histogram.
