# Membersihkan pesan
def bersihkan_pesan(pesan):
    hasil = ""

    for huruf in pesan:
        if huruf.isascii() and huruf.isalpha():
            hasil += huruf.upper()

    return hasil

# Mengubah huruf menjadi angka
def teks_ke_angka(pesan):
    hasil = []

    for huruf in pesan:
        angka = ord(huruf) - ord("A")
        hasil.append(angka)

    return hasil

# Menambahkan padding jika jumlah karakter ganjil
def tambah_padding(pesan):
    if len(pesan) % 2 != 0:
        pesan += "X"

    return pesan

# Membentuk vektor kolom 2x1
def bentuk_vektor(angka_pesan):
    daftar_vektor = []

    for i in range(0, len(angka_pesan), 2):
        vektor = [
            [angka_pesan[i]],
            [angka_pesan[i + 1]]
        ]

        daftar_vektor.append(vektor)

    return daftar_vektor

# Mengubah hasil modulo menjadi huruf
def angka_ke_teks(hasil_modulo):
    hasil = ""

    for vektor in hasil_modulo:

        angka1 = vektor[0][0]
        angka2 = vektor[1][0]

        huruf1 = chr(angka1 + ord("A"))
        huruf2 = chr(angka2 + ord("A"))

        hasil += huruf1 + huruf2

    return hasil

# Menghapus satu karakter padding yaitu (X)
def hapus_padding(pesan):

    if pesan.endswith("X"):
        return pesan[:-1]

    return pesan