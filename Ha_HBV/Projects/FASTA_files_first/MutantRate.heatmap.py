import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

Result_path = "/data18tb/datnguyen/Ha_HBV/Projects/FASTA_files_first/Variants_stats.csv"
Result_df = pd.read_csv(Result_path, sep=",")

samples = ["P76", "P77"]

Long_df = Result_df.melt(
    id_vars = ["POS"],
    value_vars = samples, 
    var_name = "Sample",
    value_name = "Has variant"
)

heatmap_df = Long_df.pivot(index="Sample", columns="POS", values="Has variant")
# print(Long_df)
plt.figure(figsize=(20,6))

colors = sns.color_palette("coolwarm", 2)
cmap = mcolors.ListedColormap(colors)  # 0 = trắng, 1 = xanh
bounds = [0, 0.5, 1]  # ngưỡng: <0.5 = 0, >=0.5 = 1
norm = mcolors.BoundaryNorm(bounds, cmap.N)

ax = sns.heatmap(
    heatmap_df,
    cmap=cmap,
    norm=norm,
    linewidths = 0.5,
    cbar_kws={
                'label': 'Variant presence',
                'ticks': [0, 1]
    },
    vmin=0,
    vmax=1
)

cbar = ax.collections[0].colorbar
cbar.ax.tick_params(labelsize=14)   # chỉnh số 0/1
cbar.ax.set_ylabel('Variant presence', fontsize=14)

plt.xticks(rotation=45, ha="right", fontsize=14)
plt.yticks(rotation=0, fontsize=14)
plt.xlabel("Sample", fontsize=20)
plt.ylabel("Variant position", fontsize=20)
plt.title("Presence/absence of variants", fontsize=25)

plt.tight_layout()
plt.savefig("mutation_presence_heatmap.png", dpi=400)
plt.close()