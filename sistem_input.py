import json
import random
import os

FILE_STOK = "stok.json"

# Membaca data stok jika file sudah tersedia
if os.path.exists(FILE_STOK):
    with open(FILE_STOK, "r") as file:
        daftar = json.load(file)
else:
    daftar = []

# Membuat kode transaksi acak
kode = "TRX" + str(random.randint(1000, 9999))

print("=== INPUT DATA STOK BARANG ===")

jumlah = int(input("Masukkan jumlah jenis barang: "))

i = 0
while i < jumlah:
    print("\nBarang ke-", i + 1)

    kode_barang = input("Masukkan kode barang: ")
    nama = input("Masukkan nama barang: ")
    stok = int(input("Masukkan jumlah stok: "))

    barang = {
        "kode": kode_barang,
        "nama": nama,
        "stok": stok
    }

    daftar.append(barang)
    i += 1

# Menyimpan data ke file stok.json
with open(FILE_STOK, "w") as file:
    json.dump(daftar, file, indent=4)

print("\nKode transaksi:", kode)
print("Data berhasil disimpan ke stok.json")

# Membaca kembali data dari file JSON
with open(FILE_STOK, "r") as file:
    data = json.load(file)

# Mencetak isi data stok
print("\n=== DATA STOK BARANG ===")

for barang in data:
    print("Kode barang:", barang["kode"])
    print("Nama barang:", barang["nama"])
    print("Jumlah stok:", barang["stok"])
    print("-------------------------")
