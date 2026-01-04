from utils import *

nama_bangun = {
    1: "Persegi",
    2: "Persegi Panjang",
    3: "Segitiga",
    4: "Jajar Genjang",
    5: "Layang-Layang",
    6: "Belah Ketupat",
    7: "Trapesium",
    8: "Lingkaran",
    9: "Pentagon",
    10: "Heksagon"
}

print("=== MENU BANGUN DATAR ===")
for i, nama in nama_bangun.items():
    print(f"{i}. {nama}")
print("11. Keluar")

pilih = int(input("Pilih bangun datar: "))

if pilih == 1:
    s = float(input("Masukkan sisi: "))
    k, l = persegi(s)

elif pilih == 2:
    p = float(input("Masukkan panjang: "))
    lb = float(input("Masukkan lebar: "))
    k, l = persegi_panjang(p, lb)

elif pilih == 3:
    a = float(input("Masukkan alas: "))
    t = float(input("Masukkan tinggi: "))
    s = float(input("Masukkan sisi miring: "))
    k, l = segitiga(a, t, s)

elif pilih == 4:
    a = float(input("Masukkan alas: "))
    s = float(input("Masukkan sisi: "))
    t = float(input("Masukkan tinggi: "))
    k, l = jajar_genjang(a, s, t)

elif pilih == 5:
    d1 = float(input("Masukkan diagonal 1: "))
    d2 = float(input("Masukkan diagonal 2: "))
    s1 = float(input("Masukkan sisi 1: "))
    s2 = float(input("Masukkan sisi 2: "))
    k, l = layang_layang(d1, d2, s1, s2)

elif pilih == 6:
    d1 = float(input("Masukkan diagonal 1: "))
    d2 = float(input("Masukkan diagonal 2: "))
    s = float(input("Masukkan sisi: "))
    k, l = belah_ketupat(d1, d2, s)

elif pilih == 7:
    a = float(input("Masukkan sisi atas: "))
    b = float(input("Masukkan sisi bawah: "))
    c = float(input("Masukkan sisi kiri: "))
    d = float(input("Masukkan sisi kanan: "))
    t = float(input("Masukkan tinggi: "))
    k, l = trapesium(a, b, c, d, t)

elif pilih == 8:
    r = float(input("Masukkan jari-jari: "))
    k, l = lingkaran(r)

elif pilih == 9:
    s = float(input("Masukkan sisi: "))
    k, l = pentagon(s)

elif pilih == 10:
    s = float(input("Masukkan sisi: "))
    k, l = heksagon(s)

elif pilih == 11:
    print("Program selesai")
    exit()

else:
    print("Pilihan tidak tersedia")
    exit()

print(f"Keliling {nama_bangun[pilih]}: {round(k,2)}")
print(f"Luas {nama_bangun[pilih]}: {round(l,2)}")