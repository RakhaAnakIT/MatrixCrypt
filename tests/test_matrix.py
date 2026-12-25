from modules.matrix import kali_matriks

# Matriks 2x2


if __name__ == "__main__":
    matriks = [
        [1, 0],
        [0, 1]
    ]

    # Vektor 2x1
    vektor = [
        [7],
        [8]
    ]

    # Proses perkalian
    hasil = kali_matriks(matriks, vektor)

    # Menampilkan hasil
    # Jalankan perintah .\.venv\Scripts\python.exe -m tests.test_matrix
    print("Hasil perkalian matriks:")
    print(hasil)
