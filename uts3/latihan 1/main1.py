from utils1 import cari_nilai_max,cari_nilai_min

data = list(map(int, input("masukkan data (pisahkan spasi): ").split()))

nilai_terbesar=cari_nilai_max(data)
nilai_terkecil=cari_nilai_min(data)

print("nilai terbesar: ",nilai_terbesar)
print("nilai terkecil: ",nilai_terkecil)