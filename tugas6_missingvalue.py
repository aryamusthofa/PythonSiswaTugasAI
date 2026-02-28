import pandas as pd
import numpy as np
import os

def main():
    print("=========================================")
    print(" ANALISIS & CLEANING MISSING VALUE PANDAS")
    print("=========================================")

    file_name = "reading_interest.csv"

    # Sentuhan Tambahan 1: Membuat dataset dummy secara otomatis jika belum ada
    if not os.path.exists(file_name):
        print("Membuat dataset simulasi Reading Interest Indonesia...\n")
        data = {
            'Provinsi': ['Jakarta', 'Jawa Barat', 'Jawa Tengah', 'Jawa Timur', 'Bali', 'Sumatera Utara'],
            'Skor_Minat_Baca': [85.5, np.nan, 72.0, 78.5, np.nan, 65.0],
            'Jumlah_Perpustakaan': [400, 650, np.nan, 700, 200, np.nan]
        }
        df_dummy = pd.DataFrame(data)
        df_dummy.to_csv(file_name, index=False)
        
    # Membaca dataset
    print("--- DATA ASLI (MASIH ADA MISSING VALUE / NaN) ---")
    dataset = pd.read_csv(file_name)
    print(dataset.to_string())

    print("\nMendeteksi total missing value per kolom:")
    print(dataset.isnull().sum().to_string())

    print("\n--- PROSES DATA CLEANING ---")
    # Sentuhan Tambahan 2: Mengisi data kosong dengan nilai rata-rata (mean)
    dataset_bersih = dataset.copy()
    rata_skor = dataset_bersih['Skor_Minat_Baca'].mean()
    rata_perpus = dataset_bersih['Jumlah_Perpustakaan'].mean()

    dataset_bersih['Skor_Minat_Baca'] = dataset_bersih['Skor_Minat_Baca'].fillna(rata_skor)
    dataset_bersih['Jumlah_Perpustakaan'] = dataset_bersih['Jumlah_Perpustakaan'].fillna(rata_perpus)

    print("Missing value berhasil diisi dengan nilai rata-rata masing-masing kolom.")

    print("\n--- DATA SETELAH DIBERSIHKAN ---")
    print(dataset_bersih.to_string())
    print("=========================================")

if __name__ == "__main__":
    main()
