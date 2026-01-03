from utils6 import total_harga, hitung_pajak, total_bayar

print("=== Program Total Pembayaran ===")

input_harga = input("Masukkan daftar harga (pisahkan dengan koma): ")
# contoh: 10000,20000,30000

daftar_harga = list(map(int, input_harga.split(",")))

total = total_harga(daftar_harga)
pajak = hitung_pajak(total)
bayar = total_bayar(total, pajak)

print("Total Harga :", total)
print("Pajak       :", pajak)
print("Total Bayar :", bayar)