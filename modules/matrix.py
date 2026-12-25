def hitung_determinan(a, b, c, d):
    determinan = (a * d) - (b * c)
    return determinan

# Menghitung FPB menggunakan algoritma Euclidean
def hitung_fpb(a, b):
    a = abs(a)
    b = abs(b)

    while b != 0:
        sisa = a % b
        a = b
        b = sisa

    return a

# Memeriksa validitas matriks kunci
def validasi_kunci(determinan):
    fpb = hitung_fpb(determinan, 26)

    return fpb == 1

# Perkalian matriks 2x2 dengan vektor 2x1
def kali_matriks(matriks, vektor):

    # Mengambil elemen matriks
    a = matriks[0][0]
    b = matriks[0][1]
    c = matriks[1][0]
    d = matriks[1][1]

    # Mengambil elemen vektor
    x = vektor[0][0]
    y = vektor[1][0]

    # Perkalian setiap baris
    baris1 = (a * x) + (b * y)
    baris2 = (c * x) + (d * y)

    # Mengembalikan hasil vektor kolom
    return [[baris1], [baris2]]

# Menghitung modulo setiap elemen vektor
def modulo_vektor(vektor, modulus=26):

    baris1 = vektor[0][0] % modulus
    baris2 = vektor[1][0] % modulus

    return [[baris1], [baris2]]