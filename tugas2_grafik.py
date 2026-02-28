import seaborn as sns
import matplotlib.pyplot as plt

def main():
    print("=========================================")
    print(" PEMBUATAN GRAFIK HISTOGRAM & SCATTER PLOT")
    print("=========================================")
    print("Memuat dataset 'tips' dari seaborn...")
    dataset_tips = sns.load_dataset('tips')

    # Membuat kanvas untuk 2 grafik berdampingan (1 baris, 2 kolom)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Grafik 1: Histogram (Kiri)
    # Menampilkan distribusi total tagihan
    sns.histplot(data=dataset_tips, x='total_bill', kde=True, color='skyblue', ax=axes[0])
    axes[0].set_title('Histogram: Distribusi Total Tagihan')
    axes[0].set_xlabel('Total Tagihan ($)')
    axes[0].set_ylabel('Frekuensi')

    # Grafik 2: Scatter Plot (Kanan)
    # Menampilkan korelasi antara tagihan dan tip, dibedakan warnanya berdasar waktu makan
    sns.scatterplot(data=dataset_tips, x='total_bill', y='tip', hue='time', s=100, palette='Set2', ax=axes[1])
    axes[1].set_title('Scatter Plot: Tagihan vs Tip')
    axes[1].set_xlabel('Total Tagihan ($)')
    axes[1].set_ylabel('Tip ($)')

    # Sentuhan Tambahan: Merapikan jarak antar grafik agar tidak bertumpuk
    plt.tight_layout()

    print("Proses selesai! Membuka jendela grafik...")
    print("Tutup jendela grafik untuk mengakhiri program.")
    print("=========================================")

    # Menampilkan hasil
    plt.show()

if __name__ == "__main__":
    main()
