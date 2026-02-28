# Program Penilaian Siswa
# Menerima nama dan nilai siswa, kemudian menampilkan status lulus/tidak lulus

def main():
    print("=" * 40)
    print("PROGRAM PENILAIAN SISWA")
    print("=" * 40)
    
    # Input nama siswa
    nama = input("Masukkan Nama Siswa: ").strip()
    
    # Validasi nama tidak kosong
    while not nama:
        print("Nama tidak boleh kosong!")
        nama = input("Masukkan Nama Siswa: ").strip()
    
    # Input dan validasi nilai siswa
    while True:
        try:
            nilai_input = input("Masukkan Nilai Siswa (0-100): ")
            nilai = float(nilai_input)
            
            # Validasi range nilai
            if nilai < 0 or nilai > 100:
                print("Nilai harus berada antara 0-100!")
                continue
            break
        except ValueError:
            print("Nilai harus berupa angka!")
    
    # Tentukan status dan pesan
    if nilai >= 75:
        status = "LULUS"
        pesan = "Selamat! Pertahankan prestasimu."
    else:
        status = "TIDAK LULUS"
        pesan = "Jangan menyerah, belajar lebih giat lagi ya."
    
    # Tampilkan hasil
    print("-" * 40)
    print(f"Nama   : {nama}")
    print(f"Nilai  : {nilai}")
    print(f"Status : {status}")
    print(f"Pesan  : {pesan}")
    print("-" * 40)

if __name__ == "__main__":
    main()
