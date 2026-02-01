def insertion_sort(data):
    for i in range(1, len(data)):
        key = data[i] # Elemen yang akan disisipkan
        j = i - 1
        
        # Geser elemen yang lebih besar dari key ke kanan
        while j >= 0 and key < data[j]:
            data[j + 1] = data[j]
            j -= 1
        
        # Letakkan key di posisi yang kosong
        data[j + 1] = key
    return data

nama = ["Zainab", "Budi", "Andi", "Siti", "Doni"]
print(f"Insertion Sort: {insertion_sort(nama)}")