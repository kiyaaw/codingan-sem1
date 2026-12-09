bulan = ["januari", "februari", "maret", "april", "mei", "juni", "juli",
         "agustus", "september", "oktober", "november", "desember"]
penjualan = [100, 20, 120, 150, 75, 30, 130, 120, 140, 160, 180, 74]

total = sum(penjualan)
print(f"total semua penjualan: {total}")
ratarata = total / len(penjualan)
print(f"ratarata penjualan: {ratarata:6.2f}")
tertinggi = max(penjualan)
print(f"penjualan tertinggi: {tertinggi:6.2f}")
idxtertinggi = penjualan.index(tertinggi)
print(f"penjualan tertinggi: {idxtertinggi}")
print("bulan dengan penjualan tertinggi: ", bulan[idxtertinggi])

print("bulan dengan penjualan di bawah rata-rata: ")
for i in range(len(penjualan)):
    if penjualan[i] < ratarata:
        print(bulan[i])

dicari = int(input("penjualan yang dicari?"))
if dicari in penjualan:
    print("data yang dicari tidak ada")
else:
    print("data yang dicari tidak ada")