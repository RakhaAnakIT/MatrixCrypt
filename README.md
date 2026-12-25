# MatrixCrypt

Simulasi Hill Cipher 2×2 untuk proyek Aljabar Matriks, Teknologi Informasi, Politeknik Caltex Riau. M. Rakha · 2555301129 · 2TIC.

## Instalasi pertama

1. Ekstrak ZIP. Di VS Code pilih **File → Open Folder**, lalu pilih folder MatrixCrypt yang memuat app.py.
2. Pastikan Python 3.12 tersedia. Buka **Terminal → New Terminal** dengan PowerShell.
3. Jalankan dua perintah berikut satu per satu. Instalasi paket membutuhkan internet.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Menjalankan aplikasi

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Jika muncul permintaan email, tekan Enter untuk melewatinya. Buka Local URL yang tercetak di terminal. Tekan Ctrl+C di terminal untuk menghentikan aplikasi.

## Demo satu menit

1. Klik **Buka Enkripsi**. Biarkan kunci bawaan [[3,3],[2,5]]. Masukkan RAKHA dan tekan **Proses Enkripsi**. Salin ZIZDRL.
2. Buka **Dekripsi**, tempel ZIZDRL, gunakan kunci yang sama dan tekan **Proses Dekripsi**. Hasil awal RAKHAX. Centang opsi hapus X untuk memperoleh RAKHA.
3. Buka **Detail Perhitungan Matematika** untuk memeriksa tiap blok. Buka **Eksplorasi Matematis** untuk OBE real, perbandingan SPL real dan modular dengan contoh tetap ZI, serta verifikasi eigen real. Panel ini terpisah dari proses utama.

## Pengujian otomatis

Buka terminal kedua di folder yang sama. Server Streamlit tidak perlu dijalankan untuk tes.

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Target akhir tes adalah OK. Peringatan missing ScriptRunContext saat AppTest mulai bisa muncul. Jika ada FAIL atau ERROR, baca nama tes dan perbedaan hasilnya.

- [Kasus uji buatan sendiri](tests/kasus.csv) memuat sembilan pesan dan hasil acuan.
- [Lembar validasi manual](docs/validasi.md) memuat perhitungan dan skenario uji.
- [Tes otomatis](tests/test_final.py) memakai unittest dan Streamlit AppTest.
- [Program utama](app.py) mengatur navigasi. Folder modules memuat fungsi matematika, views memuat antarmuka, dan assets memuat desain.

## Batasan

Gunakan pesan latihan. Hanya huruf ASCII A–Z dipertahankan dan diubah ke kapital. Tanda baca, spasi, angka, dan kapitalisasi awal tidak dapat dipulihkan. Panjang ganjil diberi satu X. Pesan A dan AX menghasilkan kode yang sama, jadi hapus X hanya bila pengirim memastikan ada padding. Kunci valid yang berbeda tetap bisa menghasilkan teks keliru.

Enkripsi memakai C = KP mod 26 dan dekripsi memakai invers K modulo 26. Kunci harus memiliki FPB(determinan, 26) = 1. Blok adalah vektor kolom dua komponen di modul atas Z/26Z. Karena 26 bukan prima, Z/26Z bukan medan. Operasi utama memakai bilangan bulat. OBE memakai pecahan eksak. Verifikasi eigen memakai pembulatan numerik sehingga bisa berbeda untuk masukan besar.
