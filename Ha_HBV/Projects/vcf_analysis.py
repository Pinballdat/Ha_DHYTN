import pandas as pd

vcf_path = "/data18tb/datnguyen/Ha_HBV/Projects/test.vcf"

df = pd.read_csv(vcf_path, sep = "\t", comment = "#", 
                 names = ["CHROM", "POS", "ID", "REF", "ALT", "QUAL", "FILTER", "INFO", "FORMAT", "P145", "P218", "P26", "P62", "P76", "P77", "P82"],
                 usecols = ["CHROM", "POS", "REF", "ALT", "P145", "P218", "P26", "P62", "P76", "P77", "P82"]
                 )
sample_cols = ["P145", "P218", "P26", "P62", "P76", "P77", "P82"]
for sample in sample_cols:
    df[sample] = df[sample].replace(r"^\..*", ".", regex=True)
    df[sample] = df[sample].replace(r"^0.*", "0", regex=True)
    df[sample] = df[sample].replace(r"^1.*", "1", regex=True)
    df[sample] = df[sample].replace(r"^2.*", "2", regex=True)
print(df)
            