from utils import *

nama_ruang = {
    1: "Kubus",
    2: "Balok",
    3: "Prisma Segitiga",
    4: "Limas Segiempat",
    5: "Tabung",
    6: "Kerucut",
    7: "Bola",
    8: "Prisma Segiempat",
    9: "Limas Segitiga",
    10: "Kerucut Terpancung"
}

print("=== MENU BANGUN RUANG ===")
for i, nama in nama_ruang.items():
    print(f"{i}. {nama}")
print("11. Keluar")

pilih = int(input("Pilih bangun ruang: "))

if pilih == 1:
    s = float(input("Masukkan sisi: "))
    lp, v = kubus(s)

elif pilih == 2:
    p = float(input("Masukkan panjang: "))
    l = float(input("Masukkan lebar: "))
    t = float(input("Masukkan tinggi: "))
    lp, v = balok(p, l, t)

elif pilih == 3:
    a = float(input("Masukkan alas segitiga: "))
    ts = float(input("Masukkan tinggi segitiga: "))
    tp = float(input("Masukkan tinggi prisma: "))
    lp, v = prisma_segitiga(a, ts, tp)

elif pilih == 4:
    s = float(input("Masukkan sisi alas: "))
    t = float(input("Masukkan tinggi limas: "))
    lp, v = limas_segiempat(s, t)

elif pilih == 5:
    r = float(input("Masukkan jari-jari: "))
    t = float(input("Masukkan tinggi: "))
    lp, v = tabung(r, t)

elif pilih == 6:
    r = float(input("Masukkan jari-jari: "))
    t = float(input("Masukkan tinggi: "))
    lp, v = kerucut(r, t)

elif pilih == 7:
    r = float(input("Masukkan jari-jari: "))
    lp, v = bola(r)

elif pilih == 8:
    p = float(input("Masukkan panjang: "))
    l = float(input("Masukkan lebar: "))
    t = float(input("Masukkan tinggi: "))
    lp, v = prisma_segiempat(p, l, t)

elif pilih == 9:
    a = float(input("Masukkan alas segitiga: "))
    ta = float(input("Masukkan tinggi alas: "))
    tl = float(input("Masukkan tinggi limas: "))
    lp, v = limas_segitiga(a, ta, tl)

elif pilih == 10:
    r1 = float(input("Masukkan jari-jari atas: "))
    r2 = float(input("Masukkan jari-jari bawah: "))
    t = float(input("Masukkan tinggi: "))
    lp, v = kerucut_terpancung(r1, r2, t)

elif pilih == 11:
    print("Program selesai")
    exit()

else:
    print("Pilihan tidak tersedia")
    exit()

print(f"Luas Permukaan {nama_ruang[pilih]}: {round(lp,2)}")
print(f"Volume {nama_ruang[pilih]}: {round(v,2)}")