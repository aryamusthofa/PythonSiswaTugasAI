import seaborn as sns
import matplotlib.pyplot as plt

def main():
    print("=========================================")
    print("      ANALISIS KORELASI DATASET IRIS     ")
    print("=========================================")
    print("Memuat dataset 'iris' dari seaborn...")

    try:
        dataset_iris = sns.load_dataset('iris')
        
        # Sentuhan Tambahan: Menghitung dan nampilin nilai korelasi Pearson di terminal
        print("\nMenghitung nilai korelasi...")
        korelasi = dataset_iris['sepal_length'].corr(dataset_iris['petal_length'])
        print("Korelasi Panjang Sepal vs Panjang Petal: " + str(round(korelasi, 2)))
        
        # Membuat grafik hubungan dengan lmplot (scatter + garis regresi tren)
        sns.lmplot(data=dataset_iris, x='sepal_length', y='petal_length', hue='species', height=5, aspect=1.5)
        
        # Mengatur judul dan label
        plt.title('Hubungan Panjang Sepal dan Panjang Petal Bunga Iris')
        plt.xlabel('Panjang Sepal (cm)')
        plt.ylabel('Panjang Petal (cm)')
        
        print("\nProses selesai! Membuka jendela grafik...")
        print("Tutup jendela grafik untuk mengakhiri program.")
        print("=========================================")
        
        plt.show()
        
    except Exception as e:
        print("Terjadi kesalahan: " + str(e))

if __name__ == "__main__":
    main()
