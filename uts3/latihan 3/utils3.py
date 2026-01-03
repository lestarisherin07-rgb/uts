def ubah_ke_angka(input_angka):
	return list(map(int, input_angka.split()))
	
def hitung_rata_rata(nilai):
	return sum( nilai) / len( nilai)
	
def status_kelulusan (rata_rata, standar):
	if rata_rata >= standar:
		return "Lulus"
	else:
		return "Tidak Lulus"