# import library yang dibutuhkan
import pandas as pds
from pathlib import Path

# membaca data mentah
df = pds.read_csv(Path("data")/"ObesityDataSet_raw.csv")

# cek duplikat data
jumlah_duplikat_data = df.duplicated().sum()
print(f"Jumlah data duplikat = {jumlah_duplikat_data}")
print()

# menghapus duplikat data
df = df.drop_duplicates()

# validasi duplikat data
jumlah_duplikat_data = df.duplicated().sum()
print(f"Jumlah data duplikat setelah dilakukan drop_duplicated = {jumlah_duplikat_data}")
print()

# simpan hasil
df.to_csv(Path("data") / "ObesityDataSet_cleaned_1.csv", index=False)
