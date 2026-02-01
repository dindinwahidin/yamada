#Tugas 2 Algoritma dan Pemrograman Bagian 1
status_member = input("Apakah Anda member? (ya/tidak): ")
total_belanja = int(input("Masukkan total belanja Anda: "))
if status_member == "ya" and total_belanja >= 700000:
    print("True")
else:
    print("False")

#Bagian 2
ipk = float(input("Masukkan IPK Anda: "))
pendapatan_orang_tua = int(input("Masukkan pendapatan orang tua Anda: "))
if ipk == 4.0 or pendapatan_orang_tua < 1500000:
    lolos_seleksi = True
else:
    lolos_seleksi = False

print(lolos_seleksi)

#Bagian 3
angka = int(input("Masukkan sebuah angka: "))
adalah_genap = (angka % 2 == 0)
adalah_ganjil = not adalah_genap

print(adalah_ganjil)

#Bagian 4
level_akses = input("Masukkan level akses Anda (Admin/Teknisi/User): ")
jam_masuk = int(input("Masukkan jam masuk Anda (0-23): "))
if level_akses == "Admin" or (level_akses == "Teknisi" and jam_masuk >= 8 and jam_masuk <= 17):
    boleh_masuk = True
else:
    boleh_masuk = False

print(boleh_masuk)