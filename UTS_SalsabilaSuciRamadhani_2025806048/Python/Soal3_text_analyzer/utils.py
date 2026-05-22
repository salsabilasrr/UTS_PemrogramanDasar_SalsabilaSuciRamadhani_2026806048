def cek_vokal(huruf):
    # Mengubah huruf menjadi huruf kecil agar bisa membaca huruf kapital
    return huruf.lower() in 'aeiou'

def cek_konsonan(huruf):
    # Mengecek apakah karakter tersebut adalah huruf alfabet DAN bukan huruf vokal
    return huruf.isalpha() and not cek_vokal(huruf)

def bersihkan_kata(kata):
    # Menghapus tanda baca di awal atau akhir kata dan mengubahnya jadi huruf kecil
    kata_bersih = ""
    for karakter in kata:
        if karakter.isalnum():  # Hanya mengambil huruf atau angka
            kata_bersih += karakter.lower()
    return kata_bersih