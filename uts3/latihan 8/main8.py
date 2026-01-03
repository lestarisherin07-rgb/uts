from utils8 import hitung_total


jumlah_konsumen = int(input("Masukkan Jumlah Konsumen: "))

for i in range(1, jumlah_konsumen + 1):
    data_harga = input(
        f"Masukkan Harga Barang yang dibeli Konsumen {i}: "
    )
    
    # ubah input menjadi list angka
    daftar_harga = list(map(int, data_harga.split()))
    
    total = hitung_total(daftar_harga)
    
    print(f"Total Pembayaran Konsumen {i}: {total}")