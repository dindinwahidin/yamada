nim_hadir = [
    "1015", "1002", "1010", "1008",
    "1020", "1005", "1012", "1001"
]

#Fungsi Linear Search
def linear_search_nim(list_nim, cari_nim):
    for i in range(len(list_nim)):
        if list_nim[i] == cari_nim:
            return i
    return -1

#Fungsi Binary Search
def binary_search_nim(list_nim, cari_nim):
    kiri = 0
    kanan = len(list_nim) - 1

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2

        if list_nim[tengah] == cari_nim:
            return tengah
        elif list_nim[tengah] < cari_nim:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    return -1

#Program Utama
print("Daftar NIM Hadir (Belum Terurut):")
print(nim_hadir)

# Input NIM
cari_nim = input("\nMasukkan NIM yang dicari: ")

# Linear Search
hasil_linear = linear_search_nim(nim_hadir, cari_nim)

if hasil_linear != -1:
    print(f"Status (Linear Search): Mahasiswa dengan NIM {cari_nim} HADIR "
          f"(Ditemukan di indeks {hasil_linear})")
else:
    print(f"Status (Linear Search): Mahasiswa dengan NIM {cari_nim} TIDAK HADIR")

#Binary Search
nim_hadir.sort()

print("\nDaftar NIM Hadir (Setelah Diurutkan):")
print(nim_hadir)

hasil_binary = binary_search_nim(nim_hadir, cari_nim)

if hasil_binary != -1:
    print(f"Status: Mahasiswa dengan NIM {cari_nim} HADIR "
          f"(Ditemukan di indeks {hasil_binary})")
else:
    print(f"Status: Mahasiswa dengan NIM {cari_nim} TIDAK HADIR")