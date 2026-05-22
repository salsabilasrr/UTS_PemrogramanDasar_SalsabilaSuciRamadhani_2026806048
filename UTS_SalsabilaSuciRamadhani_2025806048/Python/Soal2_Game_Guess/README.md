# README.md

# UTS PEMROGRAMAN DASAR
## Guess Battle Game (Python)

### Nama
[SALSABILA SUCI RAMADHANI]

### NIM
[2025806048]

---

# Penjelasan Singkat Program

## 1. main.py
File utama program yang berisi:
- Tampilan menu utama
- Input nama pemain
- Menjalankan game
- Menampilkan total skor
- Menampilkan top 5 score

---

## 2. game.py
Berisi seluruh logic permainan seperti:
- Sistem multi level
- Random angka
- Validasi input
- Sistem skor
- Loop permainan
- Kondisi menang dan kalah

---

## 3. scoreboard.py
Berisi fungsi untuk:
- Membaca file JSON
- Menyimpan skor pemain
- Mengurutkan skor tertinggi
- Menampilkan top 5 pemain terbaik

---

## 4. scores.json
File penyimpanan data skor pemain dalam format JSON.

---

# Fitur Program

- Multi-player
- Multi-level
- Sistem skor otomatis
- Penyimpanan data JSON
- Top 5 scoreboard
- Error handling
- Warna terminal menggunakan Colorama

---

# Level Permainan

## Level 1
- Range angka: 1 - 10
- Kesempatan: 3 kali

## Level 2
- Range angka: 1 - 50
- Kesempatan: 5 kali

## Level 3
- Range angka: 1 - 100
- Kesempatan: 7 kali

---

# Contoh Hasil Output (Screenshot)

## Screenshot Menu Program

![Menu Program](https://cdn.phototourl.com/free/2026-05-21-1e5677f7-7a51-4cf7-8c60-ea89b40cdbfb.png)

---

## Screenshot Gameplay

![Gameplay](https://cdn.phototourl.com/free/2026-05-21-0a3e1114-d17b-43ea-af61-81b1b2e937e5.png)

---

## Screenshot Top Score

![Top Score](https://cdn.phototourl.com/free/2026-05-21-ae191275-1bc4-4231-9b68-0106fcf2ac62.png)

---

# Instruksi Run Program

## 1. Masuk ke Folder Project

```bash
cd soal2_game_guess
```

---

## 2. Install Library

```bash
pip install colorama
```

---

## 3. Jalankan Program

```bash
python main.py
```

---

# Contoh Tampilan Program

```text
=============================================
        WELCOME TO GUESS BATTLE
=============================================

Masukkan nama pemain: 

=== LEVEL 1 ===
Tebak angka antara 1 - 10
Kesempatan: 3 kali

Masukkan tebakan: 5
Terlalu kecil!

Masukkan tebakan: 8
Tebakan benar!

Skor level: 20
```

---

# Contoh Tampilan Scoreboard

```text
=== TOP 5 SCORE ===

1. bila 220 Poin

2. suci 70 Poin

3. salsa 60 Poin

4. salsa 60 Poin

5. april 50 Poin
```