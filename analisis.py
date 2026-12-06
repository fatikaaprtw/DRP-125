from pathlib import Path
import pandas as pd

file_input = Path("data/ObesityDataSet_cleaned_2.csv")
folder_output = Path("hasil_analisis")
folder_output.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(file_input, sep=",")

# Hapus kolom indeks sisa jika masih ada
if "Unnamed: 0" in df.columns:
  df = df.drop(columns=["Unnamed: 0"])

# Menyeragamkan format nama kolom (snake_case)
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
    .str.replace("/", "_", regex=False)
)

# Membersihkan spasi pada data kategori dan menghapus duplikat
kolom_kategori = [
    "gender",
    "family_history_with_overweight",
    "favc",
    "caec",
    "smoke",
    "scc",
    "calc",
    "mtrans",
    "nobeyesdad",
]
for col in kolom_kategori:
  if col in df.columns:
    df[col] = df[col].astype(str).str.strip()

df = df.drop_duplicates()

# Memastikan tipe data numerik pada kolom angka
kolom_angka = ["age", "height", "weight", "fcvc", "ncp", "ch2o", "faf", "tue"]
for col in kolom_angka:
  if col in df.columns:
    df[col] = pd.to_numeric(
        df[col].astype(str).str.replace(",", "", regex=False), errors="coerce"
    )

print("Informasi: Data berhasil dibersihkan dan siap dianalisis.")
print(f"Dimensi Data (Baris, Kolom): {df.shape}")
print("-" * 50)

# Pengelompokan berdasarkan Rentang Usia
df["rentang_usia"] = pd.cut(
    df["age"],
    bins=[-1, 18, 25, 35, 50, 120],
    labels=["<=18", "19-25", "26-35", "36-50", ">50"],
)

# Perhitungan KPI utama
total_responden = len(df)
rata_rata_usia = df["age"].mean()
rata_rata_berat = df["weight"].mean()
rata_rata_tinggi = df["height"].mean()
rata_rata_aktivitas = df["faf"].mean() if "faf" in df.columns else 0

df_kpi = pd.DataFrame({
    "parameter_kpi": [
        "Total Responden",
        "Rata-rata Usia (Tahun)",
        "Rata-rata Berat Badan (kg)",
        "Rata-rata Tinggi Badan (meter)",
        "Rata-rata Aktivitas Fisik",
    ],
    "nilai": [
        total_responden,
        round(rata_rata_usia, 2),
        round(rata_rata_berat, 2),
        round(rata_rata_tinggi, 2),
        round(rata_rata_aktivitas, 2),
    ],
})
df_kpi.to_csv(folder_output / "01_kpi_utama.csv", index=False)

# Pengelompokkan (grouping & agregasi)
# A. Ringkasan berdasarkan Tingkat Obesitas
ringkasan_obesitas = (
    df.groupby("nobeyesdad", as_index=False)
    .agg(
        jumlah_responden=("age", "count"),
        rata_rata_berat=("weight", "mean"),
        rata_rata_usia=("age", "mean"),
        rata_rata_sayur=("fcvc", "mean"),
    )
    .sort_values("jumlah_responden", ascending=False)
)
ringkasan_obesitas.to_csv(folder_output / "02_rekap_kategori_obesitas.csv", index=False)

# B. Ringkasan berdasarkan Jenis Kelamin dan Riwayat Keluarga
ringkasan_demografi = (
    df.groupby(["gender", "family_history_with_overweight"], as_index=False)
    .agg(
        jumlah_responden=("age", "count"),
        rata_rata_berat=("weight", "mean"),
        rata_rata_tinggi=("height", "mean"),
    )
    .sort_values("jumlah_responden", ascending=False)
)
ringkasan_demografi.to_csv(folder_output / "03_ringkasan_demografi_keluarga.csv", index=False)

# Tabel Silang (Pivot Table): Tingkat Obesitas vs Moda Transportasi (mtrans)
tabel_silang = df.pivot_table(
    index="nobeyesdad",
    columns="mtrans",
    values="weight",
    aggfunc="count",
    fill_value=0,
)
tabel_silang.to_csv(folder_output / "04_tabel_silang_obesitas_transportasi.csv")

# Analisis tren, distribusi, dan peringkat
# A. Analisis distribusi berdasarkan Rentang Usia
analisis_usia = (
    df.dropna(subset=["rentang_usia"])
    .groupby("rentang_usia", as_index=False)
    .agg(
        jumlah_responden=("age", "count"),
        rata_rata_berat=("weight", "mean"),
        rata_rata_tinggi=("height", "mean"),
    )
    .sort_values("rentang_usia", ascending=True)
)
analisis_usia.to_csv(folder_output / "05_analisis_distribusi_rentang_usia.csv", index=False)

# B. Peringkat 10 Data dengan Berat Badan Tertinggi
top10_berat = df[
    [
        "age",
        "gender",
        "height",
        "weight",
        "nobeyesdad",
        "family_history_with_overweight",
    ]
].nlargest(10, "weight")
top10_berat.to_csv(folder_output / "06_top10_berat_badan.csv", index=False)

# C. Peringkat 10 Data dengan Usia Tertinggi
top10_usia = df[
    [
        "age",
        "gender",
        "height",
        "weight",
        "nobeyesdad",
        "family_history_with_overweight",
    ]
].nlargest(10, "age")
top10_usia.to_csv(folder_output / "07_top10_usia.csv", index=False)

# D. Proporsi atau Persentase Kategori Tingkat Obesitas
porsi_obesitas = df["nobeyesdad"].value_counts(normalize=True).reset_index()
porsi_obesitas.columns = ["nobeyesdad", "proporsi"]
porsi_obesitas["persentase"] = (porsi_obesitas["proporsi"] * 100).round(2)
porsi_obesitas.to_csv(folder_output / "08_persentase_porsi_obesitas.csv", index=False)

print("-" * 50)
print(
    f"Proses Selesai. Seluruh file CSV telah disimpan dalam folder '{folder_output}/'."
)