from utils7 import hitung_jumlah_digit_desimal

print("=== Program Bilangan Desimal ===")

bilangan = input("Masukkan bilangan desimal: ")

jumlah_digit = hitung_jumlah_digit_desimal(bilangan)

if jumlah_digit > 0:
    print("Jumlah digit di belakang koma:", jumlah_digit)
else:
    print("Bilangan tidak memiliki digit desimal")