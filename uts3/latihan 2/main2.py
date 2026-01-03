from utils2 import hitung_total

data = input("Masukkan Daftar Harga Barang yang dibeli: ")

# ubah input menjadi list angka
daftar_harga = list(map(int, data.split()))

total_pembayaran = hitung_total(daftar_harga)

print("Total Pembayaran:", total_pembayaran)