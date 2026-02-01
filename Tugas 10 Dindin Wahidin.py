def pangkat_rekursif(bilangan, pangkat):
    # Base case
    if pangkat == 0:
        return 1
    # Rekursif case
    else:
        return bilangan * pangkat_rekursif(bilangan, pangkat - 1)


# Contoh pemanggilan
print(pangkat_rekursif(2, 3))  # 2^3 = 8

def jumlah_list_rekursif(data):
    # Base case: list kosong
    if len(data) == 0:
        return 0
    # Rekursif case
    else:
        return data[0] + jumlah_list_rekursif(data[1:])


# Contoh pemanggilan
angka = [10, 20, 30]
print(jumlah_list_rekursif(angka))  # 60

