# DMR_benchmark_cyberDMR_analysis_module
Running analysis script:

```bash
python cyberDMR.py  --in-dir <input_directory> --out-dir <out_dir> --group1 control --group2 treatment --chroms chr1
```
Outputs `cyberDMR_result.bed` and `in_cyber.lab` files in output directory.

`in_cyber.lab` contains a list of used samples, sample group and the dataset path

`cyberDMR_result.bed` contains DMR analysis results. 
The file contains 11 tab-delimited columns without headers:
  - Chromosome – chromosome ID (e.g., chr1)
  - Start – genomic start position
  - End – genomic end position
  - CpG_count – number of CpGs in the DMR
  - Group1_methylation – average methylation level in group1
  - Group2_methylation – average methylation level in group2
  - Delta_methylation – methylation difference between the two groups
  - F_value – F-statistic value
  - p_value – raw p-value
  - q_value – Benjamini–Hochberg adjusted p-value
  - high_var_pro – Proportion of CpG sites exhibiting high within-group variability


## Omnibenchmark
Omnibenchmark expects an output gzip file containing the predicted DMRs.

The following can be used for debugging the module:
```bash
python run_cyberDMR.py --output_dir idk --name cyberdmr --output methods.called_DMRs=out/cyberdmr_predicted.gz --data out/cyberDMR_sim.tar.gz
```