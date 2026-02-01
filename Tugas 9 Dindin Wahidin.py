def sensor_kata(kalimat):
    kata_terlarang = ["bodoh", "jelek"]

    for kata in kata_terlarang:
        kalimat = kalimat.replace(kata, "*****")

    return kalimat

input_kalimat = input("Masukkan kalimat: ")
hasil = sensor_kata(input_kalimat)
print("Hasil:", hasil)