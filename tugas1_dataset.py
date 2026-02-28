import seaborn as sns
import pandas as pd

def main():
    print("=========================================")
    print(" EKSPLORASI DATASET BAWAAN SEABORN (TIPS)")
    print("=========================================")

    try:
        print("Memuat dataset 'tips' dari seaborn...")
        # Memuat dataset bawaan bernama 'tips'
        dataset_tips = sns.load_dataset('tips')
        
        print("Berhasil memuat dataset!\n")
        print("--- 5 DATA PERTAMA ---")
        # to_string() digunakan agar tabel tampil rapi di terminal
        print(dataset_tips.head(5).to_string())
        
        # Sentuhan Tambahan: Menampilkan info dimensi dataset
        print("\n--- INFORMASI TAMBAHAN ---")
        baris, kolom = dataset_tips.shape
        print("Total Keseluruhan Baris : " + str(baris))
        print("Total Keseluruhan Kolom : " + str(kolom))
        print("=========================================")
        
    except Exception as e:
        print("Terjadi kesalahan saat memuat data: " + str(e))
        print("Pastikan koneksi internet aktif karena seaborn mengunduh data dari repositori.")

if __name__ == "__main__":
    main()
