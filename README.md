# Sistem Input Stok Barang Menggunakan JSON

## Deskripsi
Program ini merupakan aplikasi sederhana berbasis Python yang digunakan untuk mengelola data stok barang. Program memungkinkan pengguna memasukkan beberapa jenis barang beserta kode, nama, dan jumlah stoknya.

Data barang disimpan secara permanen menggunakan file JSON sehingga dapat dibaca kembali ketika program dijalankan. Program juga menghasilkan kode transaksi secara acak sebagai identitas transaksi input stok.

## Fitur Program
- **Input Data Barang** – Memasukkan kode, nama, dan jumlah stok barang.
- **Penyimpanan JSON** – Menyimpan data barang ke dalam file `stok.json`.
- **Membaca Data** – Memuat data stok yang sudah tersimpan sebelumnya.
- **Kode Transaksi Acak** – Menghasilkan kode transaksi dengan format TRX.
- **Menampilkan Data Stok** – Membaca dan menampilkan seluruh data barang yang tersimpan.

## Teknologi dan Modul
Program dibuat menggunakan Python dengan beberapa modul bawaan:
- `json` – Mengelola penyimpanan dan pembacaan data JSON.
- `random` – Menghasilkan kode transaksi secara acak.
- `os` – Memeriksa keberadaan file penyimpanan.

## Konsep Pemrograman
Beberapa konsep dasar pemrograman yang diterapkan:
- Variabel dan tipe data.
- Input dan output.
- Percabangan `if-else`.
- Perulangan `while` dan `for`.
- Struktur data list dan dictionary.
- Operasi file menggunakan `open()`.
- Penyimpanan dan pembacaan data menggunakan JSON.

## Cara Menjalankan
1. Pastikan Python sudah terinstal.
2. Clone repository ini atau unduh file program.
3. Buka terminal pada folder program.
4. Jalankan perintah berikut:

```bash
python main.py
```

5. Masukkan jumlah jenis barang, kemudian isi kode, nama, dan jumlah stok setiap barang.
6. Program akan menyimpan data ke dalam file `stok.json` dan menampilkan kembali seluruh data stok.

## Format Penyimpanan
Data disimpan dalam format JSON dengan struktur seperti berikut:

```json
[
    {
        "kode": "B001",
        "nama": "Beras",
        "stok": 20
    },
    {
        "kode": "B002",
        "nama": "Gula",
        "stok": 15
    }
]
```

## Identitas
- **Nama:** Irga Mochamad Rafly
- **NPM:** 267006111160
- **Kelas:** B
- **Program Studi:** Informatika
- **Universitas:** Universitas Siliwangi

---

*Proyek ini dibuat untuk memenuhi latihan mata kuliah Algoritma dan Pemrograman.*
