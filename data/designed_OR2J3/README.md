# Designed OR2J3

This folder contains data and analysis files for ProteinMPNN-designed OR2J3 variants.

## Contents

| Section | What it contains |
|---|---|
| Surface expression | Expression measurements and statistical comparisons |
| ProteinMPNN inputs | Input structures, design conditions, and scripts |
| Sequence properties | Sequence identity, TM1/TM2 sequences, and insertion energies |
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
| `35` | OR2J3/Golf+default MPNN model |
| `36` | OR2J3/Gs+default MPNN model |
| `40` | OR2J3(Apo)+membrane MPNN model |
| `41` | OR2J3/Golf+membrane MPNN model |
| `42` | OR2J3/Gs+membrane MPNN model |

## Surface expression

- `Surface_expression_lvl_with_controls_OR2J3_engineered.R`: Generates the bar plot with raw FACS datapoints.
- `Engineered_sequences_properties/Surface expression level_engineeredonly.xlsx`: Mean and standard deviation summary.
- `Engineered_sequences_properties/Surface_expression_OR2J3_variants_Dunnett.ipynb`: Compares engineered variants with the negative control.
- `Engineered_sequences_properties/Dunnett_result_comparedtoOriginalOR2J3.xlsx`: Dunnett test results.


## Sequence properties

- `Engineered_sequences_properties/Sequence_identity_calc/`: Sequence alignments and identity calculations.
- `Engineered_sequences_properties/TM1TM2_insertion_energies.xlsx`: Predicted insertion energies for TM1 and TM2.

## ProteinMPNN scores

- `ProteinMPNN_scores/Membrane_MPNN/`: Scoring scripts and results for membrane ProteinMPNN.
- `ProteinMPNN_scores/MPNNv*_scores_42seed.csv`: Scores from the default ProteinMPNN model.
- `ProteinMPNN_scores/sRMSDsRMSF_engineeredonly_ProteinMPNNscorediff.xlsx`: Compiled sRMSD/sRMSF and score-difference results.

## MSA composition

- `mouse_OR2/`: MSAs for mouse OR2 receptors.
- `OR2J3_vers/`: MSAs for original and engineered OR2J3 variants.
- `get_jaccard_filteredMSA.ipynb`: Calculates pairwise Jaccard similarity between MSAs.
- `Get_num_aligned_filt.ipynb`: Counts aligned sequences and generates a histogram.
