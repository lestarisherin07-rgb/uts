from utils4 import jumlah_harga, parse_list, harga_diskon

data_input = input("Masukkan data harga: ")
data = parse_list(data_input)

total = jumlah_harga(data)
diskon = harga_diskon(total)
total_bayar = total - diskon

print("Total harga       :", total)
print("Diskon            :", diskon)
print("Total yang dibayar:", total_bayar)