# MatrixCrypt · Lembar validasi

Gunakan kunci bawaan K = [[3,3],[2,5]] kecuali bila dinyatakan lain. Kolom hasil berisi nilai acuan untuk dicocokkan saat demonstrasi.

| Skenario | Tindakan | Hasil yang diharapkan |
|---|---|---|
| Normal | Enkripsi RAKHA lalu dekripsi ZIZDRL | RAKHAX, lalu RAKHA jika opsi hapus X dicentang |
| Batas singular | K = [[1,2],[2,4]] | Determinan 0, tombol proses nonaktif |
| Invers real saja | Ubah K22 bawaan menjadi 4 | Determinan 6, FPB 2, kunci ditolak |
| Cek manual | Enkripsi RA | Vektor (51,34) menjadi (25,8), yaitu ZI |
| X asli | Enkripsi MATRIX lalu dekripsi KYETPB | MATRIX, biarkan opsi hapus X kosong |
| Masukan ganjil | Dekripsi ABC | Peringatan panjang dan tombol nonaktif |
| Pindah halaman | Setelah dekripsi kembali ke Dashboard lalu Dekripsi | Input dan hasil lama kosong |

## Perhitungan tangan untuk pembanding

Determinan = 3 × 5 − 3 × 2 = 9. FPB(9,26) = 1. Invers modular 9 adalah 3 karena 9 × 3 = 27 ≡ 1 (mod 26). Invers K modulo 26 adalah [[15,17],[20,9]].

RA menjadi kolom (17,0). Baris pertama menghasilkan 3 × 17 + 3 × 0 = 51. Baris kedua menghasilkan 2 × 17 + 5 × 0 = 34. Sisa pembagian dengan 26 menghasilkan (25,8), sehingga hasilnya ZI.

| Blok | K × P | Sisa modulo 26 | Huruf |
|---|---|---|---|
| RA | (51,34) | (25,8) | ZI |
| KH | (51,55) | (25,3) | ZD |
| AX | (69,115) | (17,11) | RL |
| MA | (36,24) | (10,24) | KY |
| TR | (108,123) | (4,19) | ET |
| IX | (93,131) | (15,1) | PB |

Untuk laporan, sertakan bukti hitung tanganmu dan tangkapan layar program yang menunjukkan hasil pembanding.
