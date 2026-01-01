"""
Generate dot files for a dataset of malware hierarchically slited by directories;
"""

import os
MALWARE_DATASET_ENTRYPOINT="./extract/dataset"
DOTS_PATH="./extract/dots"
process_status=0
number_of_files=3129

def explore_recursively(directory):
    global process_status
    if os.path.isdir(directory):
        if "_ghidra" not in directory:
            list_dir = os.listdir(directory)
            for dir in list_dir:
                explore_recursively(directory + "/" + dir)
    else:
        dot_file = DOTS_PATH + directory[17:].split(".")[0] + ".dot"
        log_file = DOTS_PATH + directory[17:].split(".")[0] + ".log"

        process_status+=1
        print(f"\n\nprocessing({process_status}/{number_of_files})...\n\n")

        if os.path.isfile(dot_file):
            print("nothing to do, file already processed")
            return
        print(f"running for {directory}...")
        print(f"python3 icfg_ghidra_dump.py {directory}")
        os.system(f"python3 icfg_ghidra_dump.py {directory}")
        if not os.path.exists(os.path.dirname(dot_file)):
            os.makedirs(os.path.dirname(dot_file))
        if not os.path.exists(dot_file):
            os.system(f"mv .dot {dot_file}")
            os.system(f"mv .log {log_file}")
explore_recursively(MALWARE_DATASET_ENTRYPOINT)