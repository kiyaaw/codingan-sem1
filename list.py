mhs = [
    {"nim": "10119001", "nama": "asep",
     "bahasa": {"pascal", "php", "javascript"}},
    {"nim": "10119002", "nama": "supriatna",
     "bahasa": {"php", "javascript", "python"}},
    {"nim": "10119003", "nama": "irmayanti",
     "bahasa": {"python", "pascal", "php", "java"}},
    {"nim": "10119004", "nama": "susi",
     "bahasa": {"python", "c++", "java"}},
]

print(mhs)

#solusi
#mencari banyak bahasa terbesar
terbanyak = 0
for m in mhs:
    if len(m["bahasa"]) > terbanyak:
        terbanyak = len(m["bahasa"])
print("bahasa tebanyak: ", terbanyak)

#menampilkan mahasiswa dengan kemampuan bahasa terbanyak
print("mahasiswa dengan kemampuan bahasa terbanyak")
for m in mhs:
    if len(m["bahasa"]) == terbanyak:
        print("nama: ", m["nama"])

#pemrograman apa saja yang dikuasai mahasiswa
setBahasa = set()
for m in mhs:
    for itembahasa in m["bahasa"]:
        setBahasa.add(itembahasa)

print("bahasa yang dikuasai mahasiswa")
print(setBahasa)

#bahasa pemrograman yang paling banyak dikuasai oleh mahasiswa
banyakPemakaian = {}
for bahasa in setBahasa:
    banyakPemakaian[bahasa] = 0 #create elemen bahasa
print(banyakPemakaian)

#lanjutkan menghitung bahasa
for m in mhs:
    for itembahasa in m["bahasa"]:
        banyakPemakaian[itembahasa] += 1
print(banyakPemakaian)

#cari angka terbanyak
terbanyak = max(banyakPemakaian.values())
print("bahasa terbanyak: ", terbanyak)