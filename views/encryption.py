import streamlit as st
from modules.matrix import (
    hitung_determinan,
    hitung_fpb,
    validasi_kunci,
    kali_matriks,
    modulo_vektor
)
from modules.hill_cipher import (
    bersihkan_pesan,
    teks_ke_angka,
    tambah_padding,
    bentuk_vektor,
    angka_ke_teks
)

def tampilkan_enkripsi():
    st.title("🔒 Enkripsi Pesan")

    st.write(
        "Ubah pesan asli menjadi pesan tersandi "
        "menggunakan algoritma Hill Cipher."
    )

    st.divider()

    # Membagi halaman menjadi dua kolom
    kiri, kanan = st.columns([2, 1])

    # Kolom input pesan
    with kiri:
        with st.container(border=True):
            st.subheader("📝 Pesan Asli")

            pesan = st.text_area(
                "Plaintext",
                placeholder="Masukkan pesan...",
                height=150,
                key="pesan_enkripsi",
                on_change=hapus_hasil
            )

            st.caption(f"Jumlah karakter: {len(pesan)}")

            # Membersihkan pesan
            pesan_bersih = bersihkan_pesan(pesan)

            # Menambahkan padding
            pesan_padding = tambah_padding(pesan_bersih)

            # Mencatat apakah padding ditambahkan
            ada_padding = pesan_padding != pesan_bersih

            # Konversi menjadi angka
            angka_pesan = teks_ke_angka(pesan_padding)

            # Membentuk vektor kolom
            daftar_vektor = bentuk_vektor(angka_pesan)

            if pesan_bersih:
                st.write("**Pesan setelah diproses**")
                st.code(pesan_bersih, language=None)

                st.write("**Pesan setelah padding**")
                st.code(pesan_padding, language=None)

                if ada_padding:
                    st.info("Karakter X ditambahkan sebagai padding.")
                else:
                    st.success("Padding tidak diperlukan.")

                st.write("**Representasi angka**")
                st.code(str(angka_pesan), language=None)

            elif pesan:
                st.warning("Masukkan minimal satu huruf A-Z.")

    # Kolom input matriks
    with kanan:
        with st.container(border=True):
            st.subheader("🔑 Matriks Kunci")

            kolom1, kolom2 = st.columns(2)

            with kolom1:
                a = st.number_input(
                    "K11", value=3, step=1, key="enc_a", on_change=hapus_hasil
                )

                c = st.number_input(
                    "K21", value=2, step=1, key="enc_c", on_change=hapus_hasil
                )

            with kolom2:
                b = st.number_input(
                    "K12", value=3, step=1, key="enc_b", on_change=hapus_hasil
                )

                d = st.number_input(
                    "K22", value=5, step=1, key="enc_d", on_change=hapus_hasil
                )

            # Membentuk matriks kunci
            matriks_kunci = [
                [a, b],
                [c, d]
            ]

            # Menghitung determinan
            determinan = hitung_determinan(a, b, c, d)

            # Menampilkan hasil determinan
            st.metric(
                "Determinan Matriks",
                determinan,
                border=True
            )

            # Validasi matriks kunci
            fpb = hitung_fpb(determinan, 26)
            valid = validasi_kunci(determinan)

            if valid:
                st.success(
                    f"Kunci Valid — FPB({determinan}, 26) = {fpb}"
                )
            else:
                st.error(
                    f"Kunci Tidak Valid — FPB({determinan}, 26) = {fpb}"
                )

    # Menyimpan hasil perhitungan
    hasil_perkalian = []
    hasil_modulo = []

    if valid and pesan_bersih:

        for vektor in daftar_vektor:

            # Perkalian matriks
            hasil = kali_matriks(matriks_kunci, vektor)

            # Modulo 26
            modulo = modulo_vektor(hasil)

            # Menyimpan hasil
            hasil_perkalian.append(hasil)
            hasil_modulo.append(modulo)

    # Tombol aksi
    tombol1, tombol2 = st.columns([3, 1])

    with tombol1:
        proses = st.button(
            "🔒 Proses Enkripsi",
            type="primary",
            width="stretch",
            disabled = not valid
        )

    with tombol2:
        st.button(
            "🔄 Reset",
            width="stretch",
            on_click=reset_enkripsi
        )

            # Hasil enkripsi
    st.divider()

    st.subheader("📄 Hasil Enkripsi")

        # Menyiapkan tempat penyimpanan ciphertext
    if "hasil_enkripsi" not in st.session_state:
        st.session_state.hasil_enkripsi = ""

    # Proses enkripsi
    if proses:
        if not pesan_bersih:
            st.warning("Masukkan pesan terlebih dahulu.")

        elif not valid:
            st.error("Matriks kunci tidak valid.")

        else:
            ciphertext = angka_ke_teks(hasil_modulo)

            st.session_state.hasil_enkripsi = ciphertext

            st.success("Pesan berhasil dienkripsi!")

    # Menampilkan hasil enkripsi
    st.text_area(
        "Ciphertext",
        key="hasil_enkripsi",
        height=120,
        disabled=True
    )

        # Detail perhitungan
    with st.expander("🧮 Detail Perhitungan Matematika"):
        st.write("Matriks kunci yang digunakan:")

        st.latex(
            rf"""
            K = \begin{{bmatrix}}
            {a} & {b} \\
            {c} & {d}
            \end{{bmatrix}}
            """
        )

        st.divider()

        st.write("**Perhitungan Determinan**")

        # Rumus umum
        st.latex(
            r"\det(K) = (a \times d) - (b \times c)"
        )

        # Substitusi nilai
        st.latex(
            rf"\det(K) = ({a} \times {d}) - ({b} \times {c})"
        )

        # Hasil perkalian
        st.latex(
            rf"\det(K) = {a*d} - ({b*c})"
        )

        # Hasil akhir
        st.latex(
            rf"\boxed{{\det(K) = {determinan}}}"
        )

        st.divider()

        st.write("**Validasi Matriks Kunci**")

        st.latex(
            r"\gcd(\det(K), 26) = 1"
        )

        st.latex(
            rf"\gcd({determinan}, 26) = {fpb}"
        )

        if valid:
            st.success(
                "Matriks memiliki invers modulo 26."
            )
        else:
            st.error(
                "Matriks tidak memiliki invers modulo 26."
            )

        st.divider()

        st.write("**Konversi Huruf Menjadi Angka**")

        if pesan_bersih:
            data_konversi = {
                "Huruf": list(pesan_padding),
                "Angka": angka_pesan
            }

            st.table(data_konversi)

        else:
            st.info("Masukkan pesan terlebih dahulu.")

        st.divider()

        st.write("**Pembentukan Vektor Kolom**")

        if pesan_bersih:
            st.write(f"Jumlah blok: {len(daftar_vektor)}")

            for i, vektor in enumerate(daftar_vektor):

                st.latex(
                    rf"""
                    P_{{{i+1}}} =
                    \begin{{bmatrix}}
                    {vektor[0][0]} \\
                    {vektor[1][0]}
                    \end{{bmatrix}}
                    """
                )

        st.divider()

        st.write("**Perkalian Matriks dan Modulo 26**")

        st.latex(r"C = (K \times P) \bmod 26")

        if valid and pesan_bersih:

            for i, vektor in enumerate(daftar_vektor):

                hasil = hasil_perkalian[i]
                modulo = hasil_modulo[i]

                st.write(f"**Blok {i+1}**")

                st.latex(
                    rf"""
                    \begin{{bmatrix}}
                    {a} & {b} \\
                    {c} & {d}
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
                    C_{{{i+1}}} =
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
            st.info("Masukkan pesan dan matriks kunci yang valid.")

        st.divider()

        st.write("**Konversi Angka Menjadi Huruf**")

        if st.session_state.hasil_enkripsi:

            angka_hasil = []

            for vektor in hasil_modulo:
                angka_hasil.append(vektor[0][0])
                angka_hasil.append(vektor[1][0])

            data_hasil = {
                "Angka": angka_hasil,
                "Huruf": list(st.session_state.hasil_enkripsi)
            }

            st.table(data_hasil)

            st.write("**Ciphertext Akhir**")

            st.code(
                st.session_state.hasil_enkripsi,
                language=None
            )

        else:
            st.info("Klik Proses Enkripsi terlebih dahulu.")

def reset_enkripsi():
    st.session_state.pesan_enkripsi = ""
    st.session_state.enc_a = 3
    st.session_state.enc_b = 3
    st.session_state.enc_c = 2
    st.session_state.enc_d = 5
    st.session_state.hasil_enkripsi = ""

def hapus_hasil():
    st.session_state.hasil_enkripsi = ""
