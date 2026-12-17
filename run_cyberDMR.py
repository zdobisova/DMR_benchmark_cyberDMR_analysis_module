import argparse
import os
import subprocess
import tarfile
import tempfile
import re
import shutil
import pandas as pd

argument_parser = argparse.ArgumentParser(description="Run simulation script")
argument_parser.add_argument("--output_dir")
argument_parser.add_argument("--name")
argument_parser.add_argument("--output")
argument_parser.add_argument("--data")

args = argument_parser.parse_args()
data_tar = args.data
output_filename = args.output.split("methods.called_DMRs=")[1]
output_dir = output_filename.replace(".bed", "")
os.makedirs(output_dir, exist_ok=True)


# create temp directory for extracted data
with tempfile.TemporaryDirectory() as temp_dir:
    # extract the tar.gz file to directory
    print("Retrieving data from:", args.data)
    print("Extracting data to:", temp_dir)
    with tarfile.open(data_tar, "r:gz") as tar:
        tar.extractall(path=temp_dir)

    # find cyberDMR directory in the extracted folder
    extracted_items = os.listdir(temp_dir)
    extracted_dirs = os.walk(temp_dir)
    for root, dirs, files in extracted_dirs:
        if "cyberdmr" in dirs:
            cyberdmr_dir = os.path.join(root, "cyberdmr")
            break
    print("cyberDMR directory found at:", cyberdmr_dir)

    # define groups based on filenames in the extracted directory
    groupnames = set([re.sub(r"\d", "", f.replace(".tsv", "")).strip("_") for f in os.listdir(cyberdmr_dir) if f.endswith(".tsv")])
    group1, group2 = sorted(groupnames)  # sort to ensure consistent order
    print("Group 1:", group1)
    print("Group 2:", group2)

    # find chromosome number to be processed
    with open(os.path.join(cyberdmr_dir, os.listdir(cyberdmr_dir)[0]), "r") as first_file:
        first_line = first_file.readline()
        chromosome = re.search(r"chr(\d+)", first_line).group(1)
        print("Chromosome to be processed:", chromosome)

    # set up command
    cmd = [
        "python",
        "cyberDMR.py",
        "--in-dir", cyberdmr_dir,
        "--out-dir", output_dir,
        "--group1", group1,
        "--group2", group2,
        "--chr", chromosome,
    ]
    try:
        process_output = subprocess.run(cmd, check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        print("Command failed with return code:", e.returncode)
        print("Command output:", e.output.decode())
        print("Command errors:", e.stderr.decode())
        raise

    # copy results to output file
    results_file_path = os.path.join(output_dir, "cyberDMR_result.bed")
    print("Copying results to:", output_filename)
    shutil.copy(results_file_path, output_filename)

    # read the results file and rename the header
    df = pd.read_csv(output_filename, sep='\t', header=None)
    df.columns = ["chr", "start", "end", "numC", "mean_Meth1", "mean_Meth2", "delta", "f_value", "p_value", "q_value", "high_var_pro"]
    df.to_csv(output_filename, sep='\t', index=False)