# Codes to generate SFM parameters
The folder ```AF_cluster``` is a modified form of the code from https://github.com/HWaymentSteele/AF_Cluster.

## Things need to be installed
- ColabFold<br>
Could be directly installed by conda or pip.<br>
Please notice that different ColabFold versions yield different results,<br>
But the overall result will be similar.
- PPM3.0 (from https://cggit.cc.lehigh.edu/biomembhub/ppm3_server_code)<br>
Compiling Fortran codes are required.<br> 
Follow the guidelines in file ```ppm_instructions.docx```.
- mkdssp (installed via Conda or APT)

    **Ubuntu (APT)**
    ```bash
    sudo apt-get update
    sudo apt install -y dssp
    ```

    **Conda**
    ```bash
    conda install -c conda-forge dssp
    ```


- TM-align<br>
You can locally compile the code from Yang Zhang group (https://zhanggroup.org/TM-align/) or build in conda environment. However, we assume that you compiled a C++ code locally, and run as ```./TMalign```.

We recommend to build ColabFold into separate conda environment.


## Running codes

For the time being, we will define ```/PATH_TO_MSA/INPUTS/``` as the folder with the MSA .a3m files,<br> and ```/PATH_TO_SAVE/``` as the main path for saving results.<br>
In addition, we will define ```NAME``` as the main foldername for your run.<br>
1. When the definition for input .a3m files, save path and the subject name is complete,<br>
run ```./step1_colabfold_seed5recyc6.sh``` in the ColabFold environment to run the ColabFold on Full MSA.<br>
Since the output is in .zip format for faster speed,<br>
run ```step1_unzip_and_rm_r6ss5.sh``` to unzip the results (Ignore the error message).<br>
2. To extract the rank 1 result, run DSSP, and make it into PPM input, run 
    ```bash
    ./step2_getrank1.sh
   python ./step2_PPM_input_gen.py
   ./step2_run_dssp.sh
   ```
    The file ```PPM_input_gen.py``` was wrote for the case of GPCRs.<br>
    to run PPM, move all the files in ```/PATH_TO_SAVE/NAME_unrelaxed_rank1s_ppm/``` into the folder for PPM3 files.<br>
    The script would be
    ```bash
    ./immers<NAME_unrelaxed_rank1s_ppm.inp>output_result
    ```
    After PPM is finished, move the input files and results back in ```/PATH_TO_SAVE/NAME_unrelaxed_rank1s_ppm/``` and run the ```./step2_get_TMHinfo_v2.ipynb```. Please note manual annotations as often necessary because PPM do not discriminate the helix and unstructured chain in the membrane, and GPCRs tend to have very long TM5 and TM6.
3. The definition of TM helix positions will be saved in .json format. To generate the sampled MSA, run 
    ```bash
    ./step3_run_sample_MSA_TMH.sh
    ```
    for defined MSA depth (DEPTH).<br>
    After sampling is finished, you can run ColabFold for the sampled MSA by
    ```bash
    ./step3_get_sampled_results.sh
    ./step3_unzip_and_rm_r0.sh
    ```
    in the ColabFold environment.
4. To finally calculate the SFM parameters for each protein and structural segment, you can run the codes
   ```
   step4_get_raw_RMSD_RMSF_TMHsample.ipynb
   step4_analyze_RMSD_DSSPonly_sample_TMH12v.ipynb
   step4_analyze_RMSF_DSSPonly_sample_TMH12v.ipynb
   ```
   To get the sRMSD and sRMSF in .csv format. 

## Hardware information
We ran the code in Intel i7-14700K CPU with 64GB RAM (128GB swap) for generating and sampling MSA locally.<br>
We ran ColabFold at Google Colab (A100 GPU), but running in Nvidia RTX4080 and RTX5080 worked in local runs also.
