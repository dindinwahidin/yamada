#Fungsi Perhitungan
def luas_persegi(sisi):                 #Menghitung luas persegi
    return sisi * sisi

def keliling_persegi(sisi):             #Menghitung keliling persegi
    return 4 * sisi

def luas_lingkaran(jari_jari):          #Menghitung luas lingkaran
    pi = 3.14
    return pi * jari_jari * jari_jari

def keliling_lingkaran(jari_jari):      #Menghitung keliling lingkaran
    pi = 3.14
    return 2 * pi * jari_jari


#Fungsi Menu
def tampilkan_menu():                   #Menampilkan pilihan
    print("\n=== MENU BANGUN DATAR ===")
    print("1. Persegi")
    print("2. Lingkaran")
    print("3. Keluar")

#Program utama
while True:
    tampilkan_menu()
    pilihan = input("Pilih menu (1-3): ")

    #Persegi
    if pilihan == "1":
        try:
            sisi = int(input("Masukkan panjang sisi: "))
            print("Luas Persegi     :", luas_persegi(sisi))
            print("Keliling Persegi :", keliling_persegi(sisi))
        except ValueError:
            print("Input salah! Masukkan angka yang benar.")

    #Lingkaran
    elif pilihan == "2":
        try:
            jari_jari = int(input("Masukkan jari-jari: "))
            print("Luas Lingkaran     :", luas_lingkaran(jari_jari))
            print("Keliling Lingkaran :", keliling_lingkaran(jari_jari))
        except ValueError:
            print("Input salah! Masukkan angka yang benar.")

    #Keluar
    elif pilihan == "3":
        print("Program selesai. Terima kasih!")
        break

    #Input Menu Salah
    else:
        print("Pilihan menu tidak valid. Silakan pilih 1, 2, atau 3.")