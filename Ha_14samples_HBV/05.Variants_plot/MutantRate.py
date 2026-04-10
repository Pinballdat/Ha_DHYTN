import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import math

Result_path = "/home/datnguyen/Downloads/Ha_14samples_HBV/05.Variants_plot/snp_stats.tsv"
Result_df = pd.read_csv(Result_path, sep="\t")

# print(Result_df)
def convert_rate(s):
    if isinstance(s,str) and "/" in s and s != "-":
        num, sum = s.split("/")
        return int(float(num)/float(sum)*100)
    else:
        return 0
    
Result_df["Vị trí base"] = Result_df["Vị trí base"].astype(str)
Result_df["Tỷ lệ đột biến"] = Result_df["Tỷ lệ đột biến"].apply(convert_rate)

n = 50
num_chunks = math.ceil(len(Result_df) / n)

for k in range(num_chunks):
    chunk = Result_df.iloc[k * n : (k + 1) * n]

    plt.figure(figsize=(30, 10))
    barplot = sns.barplot(data=chunk,
                x="Vị trí base",
                y="Tỷ lệ đột biến",
                color="#3C95C9")

    for i, bar in enumerate(barplot.patches):
        height = bar.get_height()
        mutation_rate = Result_df.iloc[i]["Tỷ lệ đột biến"]
        mutation_count = Result_df.iloc[i]["Số đột biến"]
        
        rate_text = f"{mutation_rate}%"
        count_text = f"(n={mutation_count})"
        
        barplot.text(bar.get_x() + bar.get_width()/2,
                    height + 0.05,
                    f"{rate_text}\n{count_text}",
                    ha='center', va='bottom', fontsize=12)


    barplot.tick_params(axis="x", rotation=90, labelsize=15)
    barplot.tick_params(axis="y", labelsize=15)
    barplot.set_xlabel("Vị trí đột biến (bp)", fontsize=18)
    barplot.set_ylabel("Tỷ lệ đột biến (%)", fontsize=18)

    # plt.title(f"Biểu đồ biểu diễn tỷ lệ đột biến theo vị trí (phần {i+1}/{num_chunks}) của nhóm bệnh Viêm khớp dạng thấp - Thoái hoá khớp",
    #           fontsize=15)
    plt.tight_layout()
    plt.savefig("Mutation_rate.png",
                dpi=400)
    plt.close()