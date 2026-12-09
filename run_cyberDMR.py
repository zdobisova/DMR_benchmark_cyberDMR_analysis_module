import argparse
import os
import subprocess
import tarfile

argument_parser = argparse.ArgumentParser(description="Run simulation script")
argument_parser.add_argument("--output_dir")
argument_parser.add_argument("--name")
argument_parser.add_argument("--output")
argument_parser.add_argument("--input")

args = argument_parser.parse_args()
output_filename = args.output.split("data=")[1]

print(args.input)
print(args.output)

# #python cyberDMR.py  --in-dir <input_directory> --out-dir <out_dir> --group1 control --group2 treatment --chroms chr1
# cmd = [
#     "python",
#     "cyberDMR.py",
#     "--in-dir", ""
# ]