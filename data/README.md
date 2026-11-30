# Data for Manuscript

This folder contains data for the manuscipt .<br>
There are 3 main folders in this folder:
```
designed_OR2J3
mouse_OR2_dataset
Sequence_fetch_phylogenetic tree
```

## Sequence_fetch_phylogenetic tree
This folder contains the input sequences to build the phylogenetic tree used in Fig. 1A.<br>
```Human_seqs``` : Human OR sequences and code used to fetch sequences.<br>
```Mouse_seqs``` : Mouse OR sequences and code used to fetch sequences.<br>
```compile_ORseqs.ipynb, OR_hm2cs.fasta``` : .ipynb file used to compile the human, mouse and consOR2 sequences to create the phylogenetic tree.<br>
```OR_hm2cs_megaalign.newick``` : generated phylogenetic tree with newick format.<br>
Other files (ex: ```OR_hm2cs_megaalign.mtsx```) : MEGA sessions to generate the phylogenetic tree.<br>

## mouse_OR2_dataset
This folder contains the dataset related to the sRMSD, sRMSF, surface expression data and correlation data for the mouse ORs.<br>
<br>
****Raw data****
<br>

```mouse_Or2_dataset.json, mouse_Or2_meanstd.xlsx``` : raw triplicates(.json) and mean/std(.xlsx) data for surface expression data.<br>
```gen_surface_expression_plot_mouse_Or2.R``` : R session file to generate histograms with raw datapoints.<br>
```Dunnett_analysis_negate_compare.ipynb, mouse_Or2_Dunnett_result_comparedtonegcontrol.csv``` : code and result for two-sided Dunnett test (comparing negative control to mouse ORs.)<br>
<br>
****sRMSD, sRMSF****<br><br>
```SFM_runs``` : sRMSD and sRMSF results for every tested MSA depth and structural segments. Folders ```4,6,8,...``` indicate the results for the designated MSA depth.<br>
>```mouse_Or2_TMHonly_sample_500_run1``` : mouse OR2 receptors<br>
>```GPCRdb_classA_result``` : Class A GPCRs with known structures in GPCRdb (control)<br>

```plot_compare_GPCRs_OR2.ipynb``` : code used to generate dot plot for sRMSD, sRMSF values for mouse OR2 receptors and controls(beta adrenergic receptors, kappa-opioid receptor, A2A adenosine receptor).
```compare_GPCRdbclassA_OR2.ipynb```: code for doing one-sided t-test(Welch's correction) for checking mouse OR2 receptors having greater SFM values than class A GPCRs with known structures<br><br>
****Correlation results****

```get_correlation.ipynb``` : code used for computing spearman correlation coefficient (and p-values) between sRMSD, sRMSF and surface expression data.<br>
```corr_results``` : folder for storing correlation coefficient and p-value results for MSA depts 4,6,8, ..., 16.<br>
```compile_corr_to_heatmap.ipynb``` : code for generating heatmaps summarizing the correlation values.<br>

## designed_OR2J3
This folder contains data related to engineered OR2J3 using ProteinMPNN.<br>

```Surface_expression_lvl_with_controls_OR2J3_engineered.R``` : R session file for generating surface expression bar plot with raw datapoints. Contains dictionary with raw triplicate data for FACS result.

****ProteinMPNN_inputs****<br>
Folder containing information for ProteinMPNN conditions used in this study.<br> 

```MPNN_input_structures``` : input .pdb files for ProteinMPNN and PPM results to find membrane-embedded residues.<br> 
```MPNN_scripts``` : bash files used to generate membrane ProteinMPNN (per_residue_label_membrane_mpnn) using LigandMPNN environment.<br>
```ProteinMPNN_information.csv``` : .csv file for detailed ProteinMPNN conditions.<br>

****Engineered_sequences_properties****<br>
Folder containing properties for engineered OR2J3 constructs.<br><br>

`Sequence_identity_calc` : Folder containing data for calculating sequence identity for TM1 and TM2<br>
>`OR2J3_species_mafft_linsi.fasta` : Aligned OR2J3 sequences from various mammals.<br>
>`OR2J3_species_align_truncTMH1_TMH2.fasta` : Truncated aligned sequences using JalView.<br>
>`Calculate_identity_OR2J3s.ipynb` : Code for calculating sequence identity values between different OR2J3 sequences.<br>
>`similarity_OR2J3_species_full_length.svg`, `similarity_OR2J3_species_TMH1TMH2.svg` : Histogram plots for calculated sequence identity values between OR2J3 sequences from different species.<br>
>`Calculate_identity_MPNNseqs.ipynb` : Code for calculating sequence identity values (for residues to be designed/TM1&TM2/full sequence) between human OR2J3 and engineered OR2J3 constructs.<br>
>`engineered_OR2J3_*_similarity.xlsx` : Sequence identity values between human OR2J3 and engineered OR2J3 constructs.<br> 
<br>

Table for individual file information
| File names | Content |
|----------|--------|
| ```MPNN_sequences_OR2J3.fasta```,  ```human_OR2_HORDE.fasta```, ```GPCRdb_classA.fasta``` | .fasta files containing enginneerd OR2J3, human OR2, and class A GPCR(from GPCRdb) sequences. |
| `OR2J3_engineered_ppm_assign.json`, `human_OR2_HORDE_ppm_assign.json`, `GPCRdb_classA_ppm_assign.json` | .json files containing membrane-embedded helix range, for calculating predicted insertion energies using DGpred server. |
| `fetch_ppm_TMseqs.ipynb` |Code for extracting membrane-embedded transmembrane regions. |
| `TM1_seqs_OR2J3_MPNN.xlsx`, `TM2_seqs_OR2J3_MPNN.xlsx`, `TM1TM2_seqs_human_OR2_HORDE.xlsx`, `TM1TM2_seqs_classA_GPCRdb.xlsx`|Resulting TM1 and TM2 sequences for engineered OR2J3 and human OR2 sequences.|
|`TM1TM2_insertion_energies.xlsx`|Calculated predicted insertion energies of membrane-embedded TM1 and TM2 segments using DGpred server (https://dgpred.cbr.su.se/index.php?p=TMpred)|
|`Surface expression level_engineeredonly.xlsx`|Mean/std summary of surface expression data for engineered OR2J3 constructs|
|`Surface_expression_OR2J3_variants_Dunnett.ipynb`|Two-sided Dunnett test code to check the difference of surface expression of engineered OR2J3 constructs compared to negative control (TRAM2-P2A-miRFP)|
|`Dunnett_result_comparedtoOriginalOR2J3.xlsx`|Two-sided Dunnett test result|
|`get_correlation_expr.ipynb`|Code for calculating spearman's correlation coefficient and p-value between TM1/2 sRMSD & sRMSF (MSA depth =8) and surface expression data|
|`sRMSDsRMSF_depth8_TM12.xlsx`|Compiled TM1/2 sRMSD & sRMSF (MSA depth = 8) values for different engineered OR2J3 constructs|
|`logmean_sRMSD_total.svg`, `logmean_sRMSD_total.svg`|Initial scatter plot for sRMSD/sRMSF - expression data for engineered OR2J3 constructs|
|`Logo_*.svg`|WebLogo result of engineered OR2J3 sequences. numbers indicate MPNN conditions(in `../ProteinMPNN_inputs/ProteinMPNN_information.csv`)|


****ProteinMPNN_scores****<br>
Folder containing information for ProteinMPNN scores of engineered OR2J3 constructs.<br><br>
```Membrane_MPNN``` : Code and files for calculating ProteinMPNN scores from membrane MPNN model based results. 
>```generate_mutated_pdbs.ipynb``` : Code for generating PDB files with same backbone with altered amino acid labels<br>
>```*_scorepdb``` : Directories containing modified PDB for running score function for alternative sequences<br>
>```*_paths.json```: JSON files for input PDB file paths for multiple input paths<br>
>```*_score.sh``` : Shell files for running score function in LigandMPNN, for engineered sequences<br> 
>```*_score_original.sh``` : Shell files for running score function in LigandMPNN, for original OR2J3. Use PDB files from ```../ProteinMPNN_inputs/MPNN_input_structures```<br>
>```*_MPNNv*_scores, *_MPNNv*_scores_original``` : Directories for raw .pt files for score results
>```get_colabdesign_like_score.ipynb``` : Code for generating final scores similar to ColabDesign logic<br>
>```*.csv``` : Final scores for engineered and original OR2J3 for each condition.<br>

```score_ProteinMPNN_check.ipynb``` : Code for generating scores for default ProteinMPNN (in ColabDesign). Run this code in Google Colab.<br>
```MPNNv*scores_42seed.csv``` : .csv files containing scores for engineered OR2J3 sequences from default MPNN model<br>
```sRMSDsRMSF_engineeredonly_ProteinMPNNscorediff.xlsx``` : Compiled excel file for |MSA|=8 TM1/2 sRMSD, sRMSF and ProteinMPNN score differences<br><br>

****ProteinMPNN_scores****<br>
Folder containing code and results for analyzing the composition of MSA.<br><br>
`mouse_OR2` : Directory containing MSAs for the mouse Or2 receptors.<br>
`OR2J3_vers` : Directory contanining MSAs for the original OR2J3 and engineered OR2J3 variants.<br> 
`*_dssp_assign.json` : JSON files containing TM helix location information for mouse Or2 receptors and OR2J3 sequences.<br>
`get_jaccard_filteredMSA.ipynb` : Jupyter notebook file for calculating jaccard similarities for every pair of MSAs. Jaccard similarities are calculated between the sets of aligned sequences in each MSA.
`Get_num_aligned_filt.ipynb` : Jupyter notebook file for calculating the number of aligned sequences in MSA and get a histogram of it.
