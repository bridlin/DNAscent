import pandas as pd
import os
import sys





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
    if len(sys.argv) == 1: 
        print('file path to signal parquet file is missing as command line argument!!!')
    else:
        signal_path = sys.argv[1]
        print(f"detect path: {signal_path}")



    # getting the detect file and bam file as df and merge them to read_df on the readID column
    for signal_file in get_signal_files(signal_path):
        print(f"signal  file: {signal_file}")

        signal = pd.read_parquet(signal_file)
        
        for (read_id, chromosome), read_signal in signal.groupby(
        ["read_id", "chromosome"]
        ):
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
        print(read_signal)

        print(
            read_signal["EdU_smooth"]
            .describe()
        )

        print(
            read_signal["EdU_smooth"]
            .notna()
            .sum()
        )

        print(
            read_signal["BrdU_smooth"]
            .describe()
        )
        
        print(
            read_signal["BrdU_smooth"]
            .notna()
            .sum()
        )


if __name__ == "__main__":
    main()
        
