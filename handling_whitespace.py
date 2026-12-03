# import library yang dibutuhkan
import pandas as pd
from pathlib import Path

# membaca data hasil pembersihan sebelumnya
df = pd.read_csv(Path("data") / "ObesityDataSet_cleaned_1.csv")

# Cek spasi berlebih pada kolom teks
print("Jumlah data unik sebelum strip:")
print("Gender:", df["Gender"].str.strip().nunique())
print("family_history_with_overweight:", df["family_history_with_overweight"].str.strip().nunique())
print("FAVC:", df["FAVC"].str.strip().nunique())
print("CAEC:", df["CAEC"].str.strip().nunique())
print("SMOKE:", df["SMOKE"].str.strip().nunique())
print("SCC:", df["SCC"].str.strip().nunique())
print("CALC:", df["CALC"].str.strip().nunique())
print("MTRANS:", df["MTRANS"].str.strip().nunique())
print("NObeyesdad:", df["NObeyesdad"].str.strip().nunique())
print()

# menghapus spasi berlebih
df["Gender"] = df["Gender"].str.strip()
df["family_history_with_overweight"] = df["family_history_with_overweight"].str.strip()
df["FAVC"] = df["FAVC"].str.strip()
df["CAEC"] = df["CAEC"].str.strip()
df["SMOKE"] = df["SMOKE"].str.strip()
df["SCC"] = df["SCC"].str.strip()
df["CALC"] = df["CALC"].str.strip()
df["MTRANS"] = df["MTRANS"].str.strip()
df["NObeyesdad"] = df["NObeyesdad"].str.strip()

# validasi setelah spasi dihapus
print("Jumlah data unik setelah strip:")
print("Gender:", df["Gender"].nunique())
print("family_history_with_overweight:", df["family_history_with_overweight"].nunique())
print("FAVC:", df["FAVC"].nunique())
print("CAEC:", df["CAEC"].nunique())
print("SMOKE:", df["SMOKE"].nunique())
print("SCC:", df["SCC"].nunique())
print("CALC:", df["CALC"].nunique())
print("MTRANS:", df["MTRANS"].nunique())
print("NObeyesdad:", df["NObeyesdad"].nunique())
print()

# simpan hasil
df.to_csv(Path("data") / "ObesityDataSet_cleaned_2.csv", index=False)