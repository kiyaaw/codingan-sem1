def jumlah (data):
    total = 0
    for elemen in data:
        total += elemen
    return total

def ratarata(data):
    return jumlah(data)/len(data)

def std(x):
    selisihratarata = 0
    rataratadata = ratarata(x)
    for i in range(len(x)):
        selisihratarata += (x[i] - rataratadata) ** 2
    return (selisihratarata /(len(x)-1)) ** 0.5
#test
data = [12, 45, 23, 12, 22]
print(f"data: {data}")
print(f"total: {jumlah(data)}")
print(f"ratarata: {ratarata(data)}")
print(f"standard: {std(data)}")