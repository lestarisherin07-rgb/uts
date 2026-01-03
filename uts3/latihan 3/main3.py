from utils3 import ubah_ke_angka, hitung_rata_rata, status_kelulusan

print("=== Program Nilai Mahasiswa ===")

nilai_input = input("Masukkan daftar nilai tugas mahasiswa (pisahkan dengan spasi): ")
standar = int(input("Masukkan standar kelulusan: "))

daftar_nilai = ubah_ke_angka(nilai_input)
rata_rata = hitung_rata_rata(daftar_nilai)
hasil = status_kelulusan(rata_rata, standar)

print("\nNilai mahasiswa:", daftar_nilai)
print("Nilai rata-rata:", rata_rata)
print("Keterangan:", hasil)