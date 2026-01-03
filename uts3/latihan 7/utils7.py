def hitung_jumlah_digit_desimal(bilangan):
    if "." in bilangan:
        bagian_desimal = bilangan.split(".")[1]
        return len(bagian_desimal)
    else:
        return 0