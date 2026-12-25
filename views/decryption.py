import streamlit as st
from views.eksplorasi import tampilkan_eksplorasi

from modules.matrix import (
    hitung_determinan,
    hitung_fpb,
    validasi_kunci,
    invers_modular,
    adjugate_matriks,
    invers_matriks,
    kali_matriks,
    modulo_vektor
)

from modules.hill_cipher import (
    bersihkan_pesan,
    teks_ke_angka,
    bentuk_vektor,
    angka_ke_teks,
    hapus_padding
)

def hapus_hasil_dekripsi():
    st.session_state.hasil_dekripsi = ""
    st.session_state.hapus_x = False


# Mengembalikan input ke kondisi awal
def reset_dekripsi():
    st.session_state.pesan_dekripsi = ""
    st.session_state.dec_a = 3
    st.session_state.dec_b = 3
    st.session_state.dec_c = 2
    st.session_state.dec_d = 5
    st.session_state.hasil_dekripsi = ""
    st.session_state.hapus_x = False

def tampilkan_dekripsi():
    st.title("🔓 Dekripsi Pesan")

    st.write(
        "Kembalikan pesan tersandi menjadi pesan asli "
        "menggunakan matriks kunci yang sesuai."
    )

    st.divider()

    kiri, kanan = st.columns([2, 1])

    # Kolom input ciphertext
    with kiri:
        with st.container(border=True):
            st.subheader("📝 Pesan Tersandi")

            pesan = st.text_area(
                "Ciphertext",
                placeholder="Masukkan pesan tersandi...",
                height=150,
                key="pesan_dekripsi",
                on_change=hapus_hasil_dekripsi
            )

            st.caption(f"Jumlah karakter: {len(pesan)}")

            pesan_bersih = bersihkan_pesan(pesan)

            if pesan_bersih:
                st.write("**Pesan setelah diproses**")
                st.code(pesan_bersih, language=None)

                angka_pesan = teks_ke_angka(pesan_bersih)

                st.write("**Representasi angka**")
                st.code(str(angka_pesan), language=None)

    # Validasi panjang ciphertext
    panjang_valid = len(pesan_bersih) % 2 == 0

    # Menyiapkan daftar vektor
    daftar_vektor = []

    if pesan_bersih and panjang_valid:
        daftar_vektor = bentuk_vektor(angka_pesan)

    if pesan_bersih and not panjang_valid:
        kiri.error(
            "Jumlah karakter ciphertext harus genap."
        )

            # Kolom matriks kunci
    with kanan:
        with st.container(border=True):
            st.subheader("🔑 Matriks Kunci")

            kolom1, kolom2 = st.columns(2)

            with kolom1:
                a = st.number_input(
                    "K11", value=3, step=1,
                    key="dec_a",
                    on_change=hapus_hasil_dekripsi
                )

                c = st.number_input(
                    "K21", value=2, step=1,
                    key="dec_c",
                    on_change=hapus_hasil_dekripsi
                )

            with kolom2:
                b = st.number_input(
                    "K12", value=3, step=1,
                    key="dec_b",
                    on_change=hapus_hasil_dekripsi
                )

                d = st.number_input(
                    "K22", value=5, step=1,
                    key="dec_d",
                    on_change=hapus_hasil_dekripsi
                )

                            # Membentuk matriks kunci
            matriks_kunci = [
                [a, b],
                [c, d]
            ]

            # Perhitungan determinan
            determinan = hitung_determinan(a, b, c, d)

            st.metric(
                "Determinan Matriks",
                determinan,
                border=True
            )

            # Validasi kunci
            fpb = hitung_fpb(determinan, 26)
            valid = validasi_kunci(determinan)

            # Perhitungan invers matriks
            inv_det = invers_modular(determinan)
            adj = adjugate_matriks(matriks_kunci)
            matriks_invers = invers_matriks(matriks_kunci)

            if valid:
                st.success(
                    f"Kunci Valid — FPB({determinan}, 26) = {fpb}"
                )
            else:
                st.error(
                    f"Kunci Tidak Valid — FPB({determinan}, 26) = {fpb}"
                )

            if matriks_invers is not None:

                st.write("**Invers Matriks Modular**")

                st.latex(
                    rf"""
                    K^{{-1}} =
                    \begin{{bmatrix}}
                    {matriks_invers[0][0]} &
                    {matriks_invers[0][1]} \\
                    {matriks_invers[1][0]} &
                    {matriks_invers[1][1]}
                    \end{{bmatrix}}
                    """
                )

    # Menyimpan hasil perhitungan dekripsi
    hasil_perkalian = []
    hasil_modulo = []

    if valid and panjang_valid and pesan_bersih:

        for vektor in daftar_vektor:

            # Perkalian dengan invers matriks
            hasil = kali_matriks(matriks_invers, vektor)

            # Modulo 26
            modulo = modulo_vektor(hasil)

            # Menyimpan hasil
            hasil_perkalian.append(hasil)
            hasil_modulo.append(modulo)

                # Tombol aksi
    tombol1, tombol2 = st.columns([3, 1])

    with tombol1:
        proses = st.button(
            "🔓 Proses Dekripsi",
            type="primary",
            width="stretch",
            disabled=not valid or not panjang_valid
        )

    with tombol2:
        st.button(
            "🔄 Reset",
            width="stretch",
            on_click=reset_dekripsi,
            key="reset_dekripsi"
        )

    st.divider()

    st.subheader("📄 Hasil Dekripsi")

    # Saat halaman dibuka kembali, input bisa kosong sementara hasil lama masih tersimpan.
    if not pesan_bersih or "hasil_dekripsi" not in st.session_state:
        st.session_state.hasil_dekripsi = ""

    # Proses dekripsi
    if proses:

        if not pesan_bersih:
            st.warning("Masukkan ciphertext terlebih dahulu.")

        elif not valid:
            st.error("Matriks kunci tidak valid.")

        elif not panjang_valid:
            st.error("Jumlah karakter harus genap.")

        else:
            plaintext = angka_ke_teks(hasil_modulo)

            st.session_state.hasil_dekripsi = plaintext

            st.success("Dekripsi selesai. Pastikan kunci sama dengan saat enkripsi.")

    # Mengambil hasil dekripsi awal
    hasil_awal = st.session_state.hasil_dekripsi

    # Nilai awal sebelum penghapusan padding
    plaintext_akhir = hasil_awal

    if hasil_awal:

        st.write("**Hasil Dekripsi Awal**")
        st.code(hasil_awal, language=None)

        # Memeriksa karakter terakhir
        if hasil_awal.endswith("X"):

            hapus_x = st.checkbox(
                "Hapus padding X terakhir",
                value=False,
                key="hapus_x"
            )

            if hapus_x:
                plaintext_akhir = hapus_padding(hasil_awal)
                st.success("Satu karakter X telah dihapus.")

            else:
                st.info(
                    "Centang jika X terakhir merupakan padding."
                )

    # Menampilkan hasil akhir
    st.write("**Plaintext Akhir**")

    st.code(plaintext_akhir, language=None)

    with st.expander("🧮 Detail Perhitungan Matematika"):
        st.write("**Matriks kunci yang digunakan**")

        st.latex(
            rf"""
            K = \begin{{bmatrix}}
            {a} & {b} \\
            {c} & {d}
            \end{{bmatrix}}
            """
        )

        st.write(f"Determinan: {determinan}")
        st.write(f"FPB: {fpb}")

        st.divider()

        st.write("**Invers Modular Determinan**")

        if matriks_invers is not None:

            st.latex(
                rf"({determinan} \times {inv_det}) \bmod 26 = 1"
            )

            st.write("**Matriks Adjugate**")

            st.latex(
                rf"""
                \operatorname{{adj}}(K) =
                \begin{{bmatrix}}
                {adj[0][0]} & {adj[0][1]} \\
                {adj[1][0]} & {adj[1][1]}
                \end{{bmatrix}}
                """
            )

            st.write("**Perkalian Skalar dan Modulo 26**")

            st.latex(
                rf"""
                K^{{-1}} =
                {inv_det}
                \begin{{bmatrix}}
                {adj[0][0]} & {adj[0][1]} \\
                {adj[1][0]} & {adj[1][1]}
                \end{{bmatrix}}
                \bmod 26
                """
            )

            st.write("**Hasil Invers Matriks**")

            st.latex(
                rf"""
                K^{{-1}} =
                \begin{{bmatrix}}
                {matriks_invers[0][0]} &
                {matriks_invers[0][1]} \\
                {matriks_invers[1][0]} &
                {matriks_invers[1][1]}
                \end{{bmatrix}}
                """
            )

        else:
            st.error("Matriks tidak memiliki invers modular.")

        st.divider()

        st.write("**Perkalian Invers Matriks dan Modulo 26**")

        st.latex(r"P = (K^{-1} \times C) \bmod 26")

        if st.session_state.hasil_dekripsi:

            for i, vektor in enumerate(daftar_vektor):

                hasil = hasil_perkalian[i]
                modulo = hasil_modulo[i]

                st.write(f"**Blok {i+1}**")

                st.latex(
                    rf"""
                    \begin{{bmatrix}}
                    {matriks_invers[0][0]} &
                    {matriks_invers[0][1]} \\
                    {matriks_invers[1][0]} &
                    {matriks_invers[1][1]}
                    \end{{bmatrix}}
                    \times
                    \begin{{bmatrix}}
                    {vektor[0][0]} \\
                    {vektor[1][0]}
                    \end{{bmatrix}}
                    =
                    \begin{{bmatrix}}
                    {hasil[0][0]} \\
                    {hasil[1][0]}
                    \end{{bmatrix}}
                    """
                )

                st.latex(
                    rf"""
                    P_{{{i+1}}} =
                    \begin{{bmatrix}}
                    {hasil[0][0]} \bmod 26 \\
                    {hasil[1][0]} \bmod 26
                    \end{{bmatrix}}
                    =
                    \begin{{bmatrix}}
                    {modulo[0][0]} \\
                    {modulo[1][0]}
                    \end{{bmatrix}}
                    """
                )

        else:
            st.info("Klik Proses Dekripsi terlebih dahulu.")

        st.divider()

        st.write("**Konversi Angka Menjadi Huruf**")

        if st.session_state.hasil_dekripsi:

            angka_hasil = []

            for vektor in hasil_modulo:
                angka_hasil.append(vektor[0][0])
                angka_hasil.append(vektor[1][0])

            data_hasil = {
                "Angka": angka_hasil,
                "Huruf": list(st.session_state.hasil_dekripsi)
            }

            st.table(data_hasil)

            st.write("**Plaintext Sebelum Padding Dihapus**")

            st.code(hasil_awal, language=None)

            st.divider()

            st.write("**Penanganan Padding**")

            if hasil_awal != plaintext_akhir:
                st.success("Padding X dihapus.")
            else:
                st.info("Tidak ada karakter yang dihapus.")

            st.write("**Plaintext Akhir**")

            st.code(plaintext_akhir, language=None)

    tampilkan_eksplorasi(matriks_kunci, matriks_invers)
