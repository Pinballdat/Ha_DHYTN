import pandas as pd

vcf_path = "/data18tb/datnguyen/Ha_HBV/Projects/FASTA_files_first/test.ann.vcf"

df = pd.read_csv(vcf_path, sep = "\t", comment = "#", 
                 names = ["CHROM", "POS", "ID", "REF", "ALT", "QUAL", "FILTER", "INFO", "FORMAT", "P145", "P218", "P26", "P62", "P76", "P77", "P82"],
                 usecols = ["CHROM", "POS", "REF", "ALT", "INFO", "P145", "P218", "P26", "P62", "P76", "P77", "P82"]
                 )
# print(df)
Type_of_variants = []
Ref_aa = []
Sample_aa = []
Pos_aa = []
# for info in df.INFO:
#     Type_of_variants.append(info.split("|")[1].replace("_variant", ""))
#     Ref_aa.append(info.split("|")[10][2:5])
#     Sample_aa.append(info.split("|")[10][len(info.split("|")[10])-3:len(info.split("|")[10])])
#     print(info.split("|")[10])
# print(Type_of_variants)

for index in df.index:
    # print(df.at[index,"ALT"])
    if len(df.at[index,"ALT"]) == 1:
        Type_of_variants.append(df.at[index, "INFO"].split("|")[1].replace("_variant", ""))
        Ref_aa.append(df.at[index, "INFO"].split("|")[10][2:5])
        Sample_aa.append(df.at[index, "INFO"].split("|")[10][len(df.at[index, "INFO"].split("|")[10])-3:len(df.at[index, "INFO"].split("|")[10])])
        Pos_aa.append(df.at[index, "INFO"].split("|")[10][5:8])
    if len(df.at[index,"ALT"]) > 1:
        types = []
        refs = []
        samples = []
        pos = []
        # print(df.at[index,"INFO"].split(";")[-1].split(","))
        list_alts = df.at[index, "ALT"].split(",")
        for nb in list_alts:
            for alt in df.at[index, "INFO"].split(";")[-1].split(","):
                if alt.replace("ANN=","").split("|")[0] == nb:
                    types.append(alt.replace("ANN=","").split("|")[1].replace("_variant", ""))
                    refs.append(alt.replace("ANN=","").split("|")[10][2:5])
                    samples.append(alt.replace("ANN=","").split("|")[10][len(alt.replace("ANN=","").split("|")[10])-3:len(alt.replace("ANN=","").split("|")[10])])
                    pos.append(alt.replace("ANN=","").split("|")[10][5:8])
        # print(types)
        # print(refs)
        Type_of_variants.append(",".join(types))
        Ref_aa.append(",".join(refs))
        Sample_aa.append(",".join(samples))
        Pos_aa.append(",".join(pos))
# print(Type_of_variants)
# print(len(Type_of_variants))
# print(Ref_aa)
# print(Sample_aa)
# print(Pos_aa)

sample_cols = ["P145", "P218", "P26", "P62", "P76", "P77", "P82"]
for sample in sample_cols:
    df[sample] = df[sample].replace(r"^\..*", ".", regex=True)
    df[sample] = df[sample].replace(r"^0.*", 0, regex=True)
    df[sample] = df[sample].replace(r"^1.*", 1, regex=True)
    df[sample] = df[sample].replace(r"^2.*", 2, regex=True)
# print(Type_of_variants)
df["Type of variants"] = Type_of_variants
df["Amino acid position in reference"] = Pos_aa
df["Amino acid in reference"] = Ref_aa
df["Amino acid in sample"] = Sample_aa
print(df)

Number_of_variants = []
Percentage_of_variants = []
for index in df.index:
    sum = 0
    for col in sample_cols:
        if df.at[index, col] != 0 and df.at[index, col] != ".":
            sum += 1
    Percentage_of_variants.append(round(sum/len(sample_cols)*100,2))
    Number_of_variants.append(sum)
df["Number of variants"] = Number_of_variants
df["Percentage of variants"] = Percentage_of_variants
df = df.drop("INFO", axis=1)

ordered_columns = ["POS", "Number of variants", "Percentage of variants", "REF", "ALT", "Type of variants", "CHROM", "Amino acid position in reference", "Amino acid in reference", "Amino acid in sample", 'P26', 'P62', 'P76', 'P77', 'P82', 'P145', 'P218']
ordered_df = df[ordered_columns]
# print(ordered_df)
ordered_df.to_csv("Variants_stats.csv", sep=",")
            