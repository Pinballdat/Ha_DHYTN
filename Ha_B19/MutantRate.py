import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import math

Result_path = "/home/datnguyen/Downloads/Ha_B19/N2_snp_statistics.xlsx"
Result_df = pd.read_excel(Result_path)

# print(Result_df)
def convert_rate(s):
    if isinstance(s,str) and "/" in s:
        num, sum = s.split("/")
        return int(float(num)/float(sum)*100)
    else:
        return float(s)
    
Result_df["POS"] = Result_df["POS"].astype(str)
Result_df["Percentage of variants"] = Result_df["Percentage of variants"].apply(convert_rate)
# Result_df[["Percentage of variants", "Number of variants"]] = Result_df["Percentage of variants"].apply(convert_rate).apply(pd.Series)
# print(Result_df)
n = 50
num_chunks = math.ceil(len(Result_df) / n)
# print(num_chunks)

for k in range(num_chunks):
    chunk = Result_df.iloc[k * n : (k + 1) * n]
    # print(chunk)



    plt.figure(figsize=(30, 10))
    barplot = sns.barplot(data=chunk,
                x="POS",
                y="Percentage of variants",
                color="#3C95C9")

    for i, bar in enumerate(barplot.patches):
        height = bar.get_height()
        mutation_rate = Result_df.iloc[i]["Percentage of variants"]
        mutation_count = Result_df.iloc[i]["Number of variants"]
        
        rate_text = f"{mutation_rate}%"
        count_text = f"(n={mutation_count})"
        
        barplot.text(bar.get_x() + bar.get_width()/2,
                    height + 0.05,
                    f"{rate_text}\n{count_text}",
                    ha='center', va='bottom', fontsize=12)
    # for container in ax.containers:
    #     ax.bar_label(container)

    barplot.tick_params(axis="x", rotation=90, labelsize=15)
    barplot.tick_params(axis="y", labelsize=15)
    barplot.set_xlabel("Variant position", fontsize=18)
    barplot.set_ylabel("Variant frequency (%)", fontsize=18)

    # plt.title(f"Biểu đồ biểu diễn tỷ lệ đột biến theo vị trí (phần {i+1}/{num_chunks}) của nhóm bệnh Viêm khớp dạng thấp - Thoái hoá khớp",
    #           fontsize=15)
    plt.tight_layout()
    plt.savefig(f"mutation_rate_{k+1}.png",
                dpi=400)
    plt.close()