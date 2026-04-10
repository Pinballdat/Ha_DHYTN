import pandas as pd
from cyvcf2 import VCF

input_path = "/home/datnguyen/Downloads/Ha_HBV_full_040126/04.VarAnnot/final_alignment.ann.vcf"

vcf = VCF(input_path)
# print(vcf)

Reference_genome = []
Variant_pos = []
Variant_count = []
Variant_percentage = []
Variant_ref = []
Variant_alt = []
Variant_type = []

Prot_pos = []
Prot_ref = []
Prot_alt = []

S24 = []
S26 = []
S35 = []
S39 = []
S50 = []
S53 = []
S71 = []

S122 = []
S128 = []
S130 = []
S156 = []
S163 = []
S170 = []
S175 = []
S177 = []
S180 = []

P145 = []
P218 = []	
P26 = []	
P62 = []	
P76 = []	
P77 = []	
P82 = []

for v in vcf:
    for v in vcf:
        Reference_genome.append(v.CHROM)
        Variant_pos.append(v.POS)
        Variant_ref.append(v.REF)
        Variant_alt.append(",".join(v.ALT[0:]))
        Variant_type.append(v.INFO.get("ANN").split(",")[0].split("|")[1].split("_")[0])
        
        Prot_pos.append(int(v.INFO.get("ANN").split(",")[0].split("|")[10][5:8]))
        Prot_ref.append(v.INFO.get("ANN").split(",")[0].split("|")[10][2:5])
        Prot_alt.append(v.INFO.get("ANN").split(",")[0].split("|")[10][8:])
        
        S122.append(v.genotypes[0][0])
        S128.append(v.genotypes[1][0])
        S130.append(v.genotypes[2][0])
        S156.append(v.genotypes[3][0])
        S163.append(v.genotypes[4][0])
        S170.append(v.genotypes[5][0])
        S175.append(v.genotypes[6][0])
        S177.append(v.genotypes[7][0])
        S180.append(v.genotypes[8][0])
        S24.append(v.genotypes[9][0])
        S26.append(v.genotypes[10][0])
        S35.append(v.genotypes[11][0])
        S39.append(v.genotypes[12][0])
        S50.append(v.genotypes[13][0])
        S53.append(v.genotypes[14][0])
        S71.append(v.genotypes[15][0])
        
        P145.append(v.genotypes[16][0])
        P218.append(v.genotypes[17][0])	
        P26.append(v.genotypes[18][0])	
        P62.append(v.genotypes[19][0])	
        P76.append(v.genotypes[20][0])	
        P77.append(v.genotypes[21][0])	
        P82.append(v.genotypes[22][0])


# print(Variant_type)
# print(Prot_pos)
# print(Prot_ref)
# print(Prot_alt)
# print(S24)
# print(S122)

data = {
    "Hệ gene tham chiếu": Reference_genome,
    "Vị trí base": Variant_pos,
    "Base tham chiếu": Variant_ref,
    "Base đột biến": Variant_alt,
    "Loại đột biến": Variant_type,
    "Vị trí acid amin đột biến": Prot_pos,
    "Acid amin tham chiếu": Prot_ref,
    "Acid amin đột biến": Prot_alt,
    "24": S24,
    "26": S26,
    "35": S35,
    "39": S39,
    "50": S50,
    "53": S53,
    "71": S71,
    "122": S122,
    "128": S128, 
    "130": S130, 
    "156": S156,
    "163": S163,
    "170": S170,
    "175": S175,
    "177": S177,
    "180": S180,
    "P145": P145,
    "P218": P218,
    "P26": P26,
    "P62": P62,
    "P76": P76,
    "P77": P77,
    "P82": P82
}

Res = pd.DataFrame(
    data
)

Res.to_csv(
    "Results.csv"
)