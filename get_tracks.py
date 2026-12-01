import signal

import pandas as pd
import os
import sys

from scipy import signal





#### FUNCTIONS ####

### select the sample names from the detect files in the results path
def get_signal_files(results_path):
    signal_files = []

    for root, dirs, files in os.walk(results_path):
        for file in files:
            if file.endswith("_signal.parquet"):
                signal_files.append(
                    os.path.join(root, file)
                )

    return signal_files





#### Main ####

def main():
    if len(sys.argv) == 2: 
        print('file path to signal parquet file is missing as command line argument!!!')
    else:
        signal_path = sys.argv[1]
        print(f"detect path: {signal_path}")
        threshold = float(sys.argv[2])
        print(f"threshold: {threshold}")



    # getting the detect file and bam file as df and merge them to read_df on the readID column
    for signal_file in get_signal_files(signal_path):
        print(f"signal  file: {signal_file}")

        signal = pd.read_parquet(signal_file)
        print(f"Rows: {len(signal):,}")
        print(f"Reads: {signal['read_id'].nunique():,}")


        brdu_reads = 0
        edu_reads = 0

        for (read_id, chromosome), read_signal in signal.groupby(
        ["read_id", "chromosome"]
        ):

            # print(read_id)
            # print(chromosome)

            read_signal = read_signal.sort_values("T_index")
        
        
            # smooth
            read_signal["EdU_smooth"] = (
            read_signal["EdU_P"]
            .rolling(100, center=True)
            .mean()
        )

            read_signal["BrdU_smooth"] = (
            read_signal["BrdU_P"]
            .rolling(100, center=True)
            .mean()
        )

            read_signal["BrdU_track"] = (
            read_signal["BrdU_smooth"] > threshold
            )

            read_signal["EdU_track"] = (
            read_signal["EdU_smooth"] > threshold
            )

            # print(
            # read_signal["BrdU_track"]
            # .value_counts()
            # )

            if read_signal["BrdU_track"].any():
                brdu_reads += 1

            if read_signal["EdU_track"].any():
                edu_reads += 1

        print(f"BrdU reads: {brdu_reads}")
        print(f"EdU reads: {edu_reads}")
       
        # print(f"smoothed Rows: {len(read_signal):,}")
        # print(f"smoothedwindows: {read_signal['BrdU_smooth'].nunique():,}")
        #print(read_signal)
        
        

            # print(
            #     read_signal["EdU_smooth"]
            #     .describe()
            # )

            # print(
            #     read_signal["EdU_smooth"]
            #     .notna()
            #     .sum()
            # )

            # print(
            #     read_signal["BrdU_smooth"]
            #     .describe()
            # )
            
            # print(
            #     read_signal["BrdU_smooth"]
            #     .notna()
            #     .sum()
            # )

            #
            # break

if __name__ == "__main__":
    main()
        
