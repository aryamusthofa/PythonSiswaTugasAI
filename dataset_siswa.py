# Program Dataset Mini: Tinggi Badan Siswa
# Menyimpan dan mengelola data menggunakan List dan Dictionary

def main():
    # 1. Data Bawaan (Statis) - List yang berisi Dictionary
    dataset_siswa = [
        {"nama": "Andi", "tinggi": 165.0},
        {"nama": "Budi", "tinggi": 170.5},
        {"nama": "Citra", "tinggi": 158.0}
    ]

    while True:
        print("\n" + "="*45)
        print(" SISTEM MANAJEMEN DATA TINGGI BADAN SISWA")
        print("="*45)
        print("1. Tampilkan Data Siswa")
        print("2. Tambah Data Siswa Baru")
        print("3. Keluar Program")
        print("-" * 45)
        
        pilihan = input("Pilih menu (1/2/3): ").strip()
        
        if pilihan == '1':
            print("\n--- DAFTAR TINGGI BADAN SISWA ---")
            if not dataset_siswa:
                print("Data masih kosong.")
            else:
                # Menampilkan data dari dalam list
                for i, siswa in enumerate(dataset_siswa, start=1):
                    print(f"{i}. Nama: {siswa['nama']} \t| Tinggi: {siswa['tinggi']} cm")
                    
        elif pilihan == '2':
            print("\n--- TAMBAH DATA BARU ---")
            nama = input("Masukkan Nama Siswa: ").strip()
            
            # Validasi nama tidak boleh kosong
            if not nama:
                print("Error: Nama tidak boleh kosong!")
                continue # Kembali ke menu awal
            
            # Validasi tinggi harus angka
            try:
                tinggi = float(input(f"Masukkan Tinggi Badan {nama} (cm): "))
                if tinggi <= 0:
                    print("Error: Tinggi badan harus lebih dari 0!")
                    continue
                
                # 2. Input Dinamis: Menyimpan dalam Dictionary lalu ditambah ke List
                dataset_siswa.append({"nama": nama, "tinggi": tinggi})
                print(f"Sukses! Data '{nama}' berhasil ditambahkan ke dataset.")
                
            except ValueError:
                print("Error: Tinggi badan harus berupa angka!")
                
        elif pilihan == '3':
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            break # Keluar dari perulangan / program berhenti
            
        else:
            print("\nPilihan tidak valid. Silakan ketik angka 1, 2, atau 3.")

if __name__ == "__main__":
    main()