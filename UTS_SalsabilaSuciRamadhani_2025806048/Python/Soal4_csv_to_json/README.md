# UTS PEMROGRAMAN DASAR
## Konversi Data CSV ke JSON (Python)

### Nama
[SALSABILA SUCI RAMADHANI]

### NIM
[2025806048]

---

# Penjelasan Singkat Program

## 1. convert.py
File utama program yang berfungsi untuk:
- Membaca file CSV hasil program C
- Menampilkan data mahasiswa dengan rapi
- Menghitung rata-rata nilai akhir mahasiswa
- Mengonversi data ke format JSON
- Menyimpan hasil konversi ke file JSON

---

## 2. data_mahasiswa.csv
File input hasil dari program C pada soal 1 yang berisi data mahasiswa seperti:
- Nama
- NIM
- Nilai Tugas
- Nilai UTS
- Nilai UAS
- Nilai Akhir
- Mutu

---

## 3. data_mahasiswa.json
File hasil konversi dari format CSV ke JSON yang digunakan untuk pertukaran data antar sistem.

---

# Fitur Program

- Membaca file CSV
- Menampilkan data mahasiswa dengan format tabel
- Menghitung rata-rata nilai akhir
- Konversi otomatis CSV ke JSON
- Penyimpanan data JSON
- Error handling file
- Format output rapi dan mudah dibaca

---

# Struktur Project

```plaintext
soal4_csv_to_json/
├── convert.py
├── data_mahasiswa.csv
├── data_mahasiswa.json
└── README.md
```

---

# Struktur Data Mahasiswa

## Data yang Digunakan
- Nama
- NIM
- Nilai Tugas
- Nilai UTS
- Nilai UAS
- Nilai Akhir
- Mutu

---

# Rumus Nilai Akhir

```text
Nilai Akhir =
(30% × Tugas) +
(30% × UTS) +
(40% × UAS)
```

---

# Kriteria Mutu

```text
A : >= 85
B : >= 70
C : >= 55
D : >= 40
E : < 40
```

---

# Contoh Isi CSV

```csv
Nama, NIM, Tugas, UTS, UAS, NilaiAkhir, Mutu

salsa, 2025806048,100.0,90.0,100.0,97.0,A
isma, 2025806071,100.0,20.0,70.0,64.0,с
april, 2025806071,80.0,90.0,100.0,91.0,Α
```

---

# Contoh Hasil JSON

```json
[
    {
        {
"nama": "salsa",
"nim": "2025806048",
"nilai_akhir": 100.0,
"mutu": "90.0"
},
"nama": "isma",
"nim": "2025806071",
"nilai_akhir": 100.0,
"mutu": "20.0"
},
{
"nama": "april",
"nim": "2025806071",
"nilai_akhir": 80.0,
"mutu": "90.0"
    }
]
```

---

# Cara Running Program

## 1. Pastikan File Sudah Lengkap

Pastikan folder project berisi file berikut:

```plaintext
soal4_csv_to_json/
├── convert.py
├── data_mahasiswa.csv
└── README.md
```

---

## 2. Jalankan Program C Terlebih Dahulu

Pada program C soal 1:
- Tambahkan data mahasiswa
- Pilih menu:

```text
5. Simpan CSV
```

Program C akan otomatis membuat file:

```plaintext
data_mahasiswa.csv
```

---

## 3. Pindahkan File CSV

Copy file:

```plaintext
data_mahasiswa.csv
```

ke folder:

```plaintext
soal4_csv_to_json/
```

---

## 4. Buka Terminal / CMD

Masuk ke folder project:

```bash
cd soal4_csv_to_json
```

---

## 5. Jalankan Program Python

```bash
python convert.py
```

atau jika menggunakan Python3:

```bash
python3 convert.py
```

---

## 6. Hasil Program

Program akan:
- Membaca data dari file CSV
- Menampilkan data mahasiswa
- Menghitung rata-rata nilai akhir
- Membuat file JSON otomatis

---

## 7. File JSON Akan Muncul

Setelah program berhasil dijalankan, otomatis akan muncul file:

```plaintext
data_mahasiswa.json
```

di dalam folder project.

---

# Contoh Tampilan Program

```text
==============================================================
               DATA MAHASISWA
==============================================================

No  Nama           NIM            Nilai Akhir   Mutu
--------------------------------------------------------------
Nama: salsa  | NIM: 2025806048 |Nilai: 100.0 | Mutu:90.0
Nama: isma   | NIM: 2025806071 |Nilai: 100.0 | Mutu: 20.0
Nama: april  | NIM: 2025806071 |Nilai: 80.0  | Mutu: 90.0

=== STATISTIK ===

Rata-rata Nilai Akhir: 93.33
==============================================================

Rata-rata Nilai Akhir : 90.10

Data berhasil dikonversi ke data_mahasiswa.json
```

---

# Screenshot Program

## Screenshot Struktur Folder

![Struktur Folder](https://cdn.phototourl.com/free/2026-05-21-1f692d7a-eaea-47d5-920e-88d46cb5ec20.png)

---

## Screenshot Program Berjalan

![Program Running](https://cdn.phototourl.com/free/2026-05-21-d6ddca7b-9cf9-4a22-b36d-326a56b0d3ea.png)

---

## Screenshot File JSON

![JSON Result](https://cdn.phototourl.com/free/2026-05-21-a1f16703-35d8-4042-a987-6a7160751e70.png)

---

# Studi Kasus

Program ini mensimulasikan proses pertukaran data antar sistem akademik menggunakan format berbeda, yaitu:

```text
CSV ↔ JSON
```

Konsep ini banyak digunakan pada:
- Sistem akademik
- Database
- API
- Web service
- Integrasi antar aplikasi

---

# Kesimpulan

Program berhasil:
- Membaca data dari file CSV
- Mengolah dan menampilkan data mahasiswa
- Menghitung rata-rata nilai akhir
- Mengonversi data ke format JSON
- Menyimpan hasil konversi secara otomatis

Program dibuat menggunakan bahasa Python dan terintegrasi dengan program C dari soal 1.