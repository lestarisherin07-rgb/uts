from utils9 import hitung_rata

jumlah_mahasiswa = int(input("Masukkan Jumlah Mahasiswa: "))

for i in range(1, jumlah_mahasiswa + 1):
    nilai_input = input(f"Masukkan Nilai Mahasiswa {i}: ")
    
    # ubah input string menjadi list angka
    nilai = list(map(float, nilai_input.split()))
    
    rata = hitung_rata(nilai)
    print(f"Rata - Rata Nilai Mahasiswa {i}: {rata}")