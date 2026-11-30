# Mouse OR2 dataset

This folder contains surface expression measurements and sRMSD/sRMSF analyses for mouse OR2 receptors(+Class A GPCR receptors with reported structures), along with correlation analyses between SFM parameters and surface expression.

## Surface expression

The raw measurements are at least triplicates. Summary statistics and analysis files are also provided.

| File | Description |
|---|---|
| `mouse_Or2_dataset.json` | Raw triplicate surface expression data |
| `mouse_Or2_meanstd.xlsx` | Mean and standard deviation of surface expression (Fig. 1F) |
| `gen_surface_expression_plot_mouse_Or2.R` | Generates histograms with raw datapoints (Extended Data Fig. 1B) |
| `Dunnett_analysis_negate_compare.ipynb` | Performs a two-sided Dunnett test comparing mouse ORs with the negative control |
| `mouse_Or2_Dunnett_result_comparedtonegcontrol.csv` | Dunnett test results |

## Calculated SFM parameters

`SFM_runs/` contains sRMSD and sRMSF results for different MSA depths and structural segments. Folder names such as `4`, `6`, and `8` indicate the MSA depth used.

| Directory | Description |
|---|---|
| `mouse_Or2_TMHonly_sample_500_run1/` | Results for mouse OR2 receptors |
| `GPCRdb_classA_result/` | Results for Class A GPCRs with known structures, used as controls |

- `plot_compare_GPCRs_OR2.ipynb`: Generates dot plots comparing mouse OR2 receptors with selected GPCR controls, including beta-adrenergic receptors, the kappa-opioid receptor, and the A2A adenosine receptor.
- `compare_GPCRdbclassA_OR2.ipynb`: Performs one-sided Mann-Whitney's U-test to assess whether mouse OR2 receptors have greater SFM values than Class A GPCRs with known structures.

## Correlation analysis

These files examine the relationship between sRMSD, sRMSF, and surface expression.

- `get_correlation.ipynb`: Calculates Spearman correlation coefficients and p-values.
- `corr_results/`: Stores correlation results for MSA depths 4, 6, 8, and higher.
- `compile_corr_to_heatmap.ipynb`: Generates heatmaps summarizing the correlation results.
