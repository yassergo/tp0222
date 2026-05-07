
import pandas as pd
import os

file_path = "gender_voice_dataset.csv"

# =========================================
# CHECK FILE
# =========================================
print("📁 Checking file...")

if not os.path.exists(file_path):
    print("❌ ERROR: File not found!")
    print("📌 تأكد أن الملف موجود هنا:")
    print(os.getcwd())
    print("\n📂 الملفات الموجودة في المجلد:")
    print(os.listdir())
    exit()

print("✅ File found!")

# =========================================
# PART 1: USING CHUNKS
# =========================================

print("\n=== Using Chunks ===")

chunk_size = 10000
total = 0
count = 0

for i, chunk in enumerate(pd.read_csv(file_path, chunksize=chunk_size)):
    
    if i == 0:
        print("\n📊 First chunk preview:")
        print(chunk.head())

    if "meanfreq" in chunk.columns:
        total += chunk["meanfreq"].sum()
        count += len(chunk)

if count > 0:
    print("\n✅ Average meanfreq =", total / count)
else:
    print("⚠️ Column 'meanfreq' not found!")

# =========================================
# PART 2: USING DASK
# =========================================

print("\n=== Using Dask ===")

try:
    import dask.dataframe as dd

    df_dask = dd.read_csv(file_path)

    print("\n📊 Dask preview:")
    print(df_dask.head())

    if "meanfreq" in df_dask.columns:
        mean_value = df_dask["meanfreq"].mean().compute()
        print("\n✅ Dask Mean =", mean_value)
    else:
        print("⚠️ Column 'meanfreq' not found!")

except ImportError:
    print("❌ Dask not installed → pip install dask")

# =========================================
# PART 3: USING COMPRESSION
# =========================================

print("\n=== Using Compression ===")

compressed_file = "gender_voice_dataset.csv.gz"

if not os.path.exists(compressed_file):
    print("📦 Creating compressed file...")

    df_temp = pd.read_csv(file_path)
    df_temp.to_csv(compressed_file, index=False, compression="gzip")

    print("✅ Compressed file created!")

df_compressed = pd.read_csv(compressed_file, compression="gzip")

print("\n📊 Compressed preview:")
print(df_compressed.head())

if "meanfreq" in df_compressed.columns:
    print("\n✅ Compressed Mean =", df_compressed["meanfreq"].mean())

# =========================================
# END
# =========================================

print("\n🎉 TP02 Completed Successfully!")