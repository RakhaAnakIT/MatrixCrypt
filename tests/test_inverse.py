from modules.matrix import (
    hitung_determinan,
    invers_modular,
    adjugate_matriks,
    invers_matriks
)


if __name__ == "__main__":
    matriks = [
        [3, 3],
        [2, 5]
    ]

    det = hitung_determinan(3, 3, 2, 5)
    inv_det = invers_modular(det)
    adj = adjugate_matriks(matriks)
    hasil = invers_matriks(matriks)

    print("Matriks awal:", matriks)
    print("Determinan:", det)
    print("Invers determinan:", inv_det)
    print("Adjugate:", adj)
    print("Invers matriks:", hasil)
