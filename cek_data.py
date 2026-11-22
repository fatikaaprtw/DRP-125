import pandas as pd

df = pd.read_csv("ObesityDataSet_raw_and_data_sinthetic.csv", sep=",")

print(df.shape)
print(df.head())

# cek kesehatan data (kosong, duplikat, tipe data)
print(df.isna().sum())
df.info()

# cek duplikat
print("Jumlah data duplikat: ",df.duplicated().sum())

# cek penulisan
print("\nGender:")
print(df["Gender"].value_counts())

print("\nRiwayat Keluarga Overweight:")
print(df["family_history_with_overweight"].value_counts())

print("\nFAVC:")
print(df["FAVC"].value_counts())

print("\nCAEC:")
print(df["CAEC"].value_counts())

print("\nSMOKE:")
print(df["SMOKE"].value_counts())

print("\nSCC:")
print(df["SCC"].value_counts())

print("\nCALC:")
print(df["CALC"].value_counts())

print("\nTransportasi:")
print(df["MTRANS"].value_counts())

print("\nLevel Obesitas:")
print(df["NObeyesdad"].value_counts())

# cek kolom dengan type float atau int
print("\nStatistik Deskriptif:")
kolom_numerik = [
    "Age",
    "Height",
    "Weight",
    "FCVC",
    "NCP",
    "CH2O",
    "FAF",
    "TUE"
]

print(df[kolom_numerik].describe())

# Cek spasi berlebih pada kolom teks
print("\nJumlah Data Unik Setelah Strip:")
print("Gender:", df["Gender"].str.strip().nunique())
print("family_history_with_overweight:", df["family_history_with_overweight"].str.strip().nunique())
print("FAVC:", df["FAVC"].str.strip().nunique())
print("CAEC:", df["CAEC"].str.strip().nunique())
print("SMOKE:", df["SMOKE"].str.strip().nunique())
print("SCC:", df["SCC"].str.strip().nunique())
print("CALC:", df["CALC"].str.strip().nunique())
print("MTRANS:", df["MTRANS"].str.strip().nunique())
print("NObeyesdad:", df["NObeyesdad"].str.strip().nunique())

# Hapus spasi berlebih
df["Gender"] = df["Gender"].str.strip()
df["family_history_with_overweight"] = df["family_history_with_overweight"].str.strip()
df["FAVC"] = df["FAVC"].str.strip()
df["CAEC"] = df["CAEC"].str.strip()
df["SMOKE"] = df["SMOKE"].str.strip()
df["SCC"] = df["SCC"].str.strip()
df["CALC"] = df["CALC"].str.strip()
df["MTRANS"] = df["MTRANS"].str.strip()
df["NObeyesdad"] = df["NObeyesdad"].str.strip()

# Cek nilai minimum, median, dan maksimum
print("\nNilai Minimum, Median, Maksimum:")
print(df[kolom_numerik].describe().T[["min", "50%", "max"]])

# Cek nilai tidak wajar pada Age, Height, Weight
print("Jumlah Age <= 0:")
print((df["Age"] <= 0).sum())

print("Jumlah Height <= 0:")
print((df["Height"] <= 0).sum())

print("Jumlah Weight <= 0:")
print((df["Weight"] <= 0).sum())

# Hapus data duplikat
df = df.drop_duplicates()

print("\nUkuran data setelah cleansing:")
print(df.shape)