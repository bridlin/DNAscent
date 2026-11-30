import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.nonparametric.smoothers_lowess import lowess


reads = pd.read_parquet("../../detect-test/FBG84466_pass_barcode14_7adce89a_00000000_0_reads.parquet")

edu_reads = reads[
    reads["EdU_%"] > 20
]

print(edu_reads)


print("number of reads with EdU_% > 20: ", len(edu_reads))
print(len(edu_reads))

print(edu_reads.head())

print("20 most EdU enriched reads:")

top_edu = reads.nlargest(20, "EdU_%")

print(top_edu[["read_id", "EdU_%", "BrdU_%"]])


brdu_reads = reads[
    reads["BrdU_%"] > 20
]

print(brdu_reads)


print("number of reads with BrdU_% > 20: ", len(brdu_reads))
print(len(brdu_reads))

print(brdu_reads.head())

print("20 most BrdU enriched reads:")

top_brdu = reads.nlargest(20, "BrdU_%")

print(top_brdu[["read_id", "EdU_%", "BrdU_%"]])




read_id = top_edu.iloc[0]["read_id"]
print(read_id)


print("DESCRIBTION OF EdU_% COLUMNS")
print(reads["EdU_%"].describe())
print("DESCRIBTION OF BrdU_% COLUMNS")
print(reads["BrdU_%"].describe())



signal = pd.read_parquet(
    "../../detect-test/FBG84466_pass_barcode14_7adce89a_00000000_0_signal.parquet"
)

read_id="de0511fc-2236-485d-be94-20b2fcb4c11a"

read = reads[
    reads["read_id"] == read_id
]

read_info = reads.loc[
    reads["read_id"] == read_id,
    [
        "read_id",
        "chromosome",
        "total_T",
        "EdU_sites",
        "BrdU_sites",
        "EdU_%",
        "BrdU_%",
        "mapping_quality"
    ]
]

# print(read_info.T)


# print(read)


read_signal = signal[
    signal["read_id"] == read_id
]


print("read_signal is ")
print(read_signal)

print(read_signal.groupby(
    ["read_id", "chromosome"]
).size())

print(read_signal["chromosome"].value_counts())



# read_signal = read_signal[
#     read_signal["chromosome"] == "Chr2_core_Tb427v10"
# ]




plt.figure(figsize=(12,4))

plt.scatter(
    read_signal["T_index"],
    read_signal["EdU_P"],
    s=3,
    color="blue",
    alpha=0.5,
    label="EdU"
)

plt.scatter(
    read_signal["T_index"],
    read_signal["BrdU_P"],
    s=3,
    color="red",
    alpha=0.5,
    label="BrdU"
)

plt.legend()

plt.xlabel("T index")
plt.ylabel("Probability")

plt.title(read_id)

plt.savefig(
    f"../../detect-test/{read_id}_2.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

### roling average with window size 50

read_signal["EdU_roll50"] = (
    read_signal["EdU_P"]
    .rolling(window=50, center=True)
    .mean()
)

read_signal["BrdU_roll50"] = (
    read_signal["BrdU_P"]
    .rolling(window=50, center=True)
    .mean()
)

plt.figure(figsize=(12,4))

plt.plot(
    read_signal["T_index"],
    read_signal["EdU_roll50"],
    color="blue",
    linewidth=2,
    label="EdU"
)

plt.plot(
    read_signal["T_index"],
    read_signal["BrdU_roll50"],
    color="red",
    linewidth=2,
    label="BrdU"
)

plt.ylim(0, 1)

plt.xlabel("T index")
plt.ylabel("Rolling mean probability")
plt.title(read_id)

plt.legend()

plt.savefig(
    f"../../detect-test/{read_id}_rolling-window50.png",
    dpi=300,
    bbox_inches="tight"
)


plt.show()


## plot with lowess smoothing



edu_lowess = lowess(
    read_signal["EdU_P"],
    read_signal["T_index"],
    frac=0.05
)

brdu_lowess = lowess(
    read_signal["BrdU_P"],
    read_signal["T_index"],
    frac=0.05
)



plt.figure(figsize=(12,4))

plt.plot(
    edu_lowess[:,0],
    edu_lowess[:,1],
    color="blue",
    label="EdU LOWESS"
)

plt.plot(
    brdu_lowess[:,0],
    brdu_lowess[:,1],
    color="red",
    label="BrdU LOWESS"
)

plt.xlabel("T index")
plt.ylabel("lowess smoothed probability")
plt.title(read_id)

plt.ylim(0, 1)

plt.legend()


plt.savefig(
    f"../../detect-test/{read_id}_lowess.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()