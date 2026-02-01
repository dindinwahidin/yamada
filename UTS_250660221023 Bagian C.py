nilai_tpa = int(input("Masukkan nilai TPA: "))
nilai_wawancara = int(input("Masukkan nilai wawancara "))
apakah_buta_warna = input("Apakah buta warna? (ya/tidak): ").lower()

apakah_buta_warna = True if apakah_buta_warna == "ya" else False

diterima = (nilai_tpa >= 80) and (nilai_wawancara >= 75) and (apakah_buta_warna == False)

print(diterima)