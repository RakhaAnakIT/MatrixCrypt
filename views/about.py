import streamlit as st


def tampilkan_tentang():
    st.title("Tentang MatrixCrypt")
    st.caption("Proyek akhir Aljabar Matriks · Teknologi Informasi · Politeknik Caltex Riau")
    st.write(
        "MatrixCrypt membantu mahasiswa mempelajari Hill Cipher dengan mengikuti "
        "perubahan setiap pasangan huruf menjadi angka, vektor kolom, dan pesan tersandi."
    )

    # Kolom kiri lebih lebar agar contoh mudah dibaca.
    kiri, kanan = st.columns([2, 1])

    with kiri:
        with st.container(border=True):
            st.subheader("🔐 Cara kerja MatrixCrypt")
            st.write("**Enkripsi** mengalikan setiap vektor pesan dengan matriks kunci 2×2, lalu mengambil sisa pembagian dengan 26.")
            st.write("**Dekripsi** menggunakan invers matriks kunci modulo 26 untuk mengembalikan huruf semula.")
            st.caption("Contoh dengan matriks kunci bawaan")
            st.code("RAKHA → RAKHAX → ZIZDRL", language=None)
            st.write("Huruf X melengkapi pasangan terakhir. Saat dekripsi, hapus X terakhir hanya jika huruf itu memang tambahan.")
            st.divider()
            st.write("Buka **Dekripsi → Eksplorasi Matematis** untuk mempelajari OBE, SPL, serta nilai dan vektor eigen.")

    with kanan:
        with st.container(border=True):
            st.subheader("👤 Pengembang")
            st.write("**M. Rakha**")
            st.caption("2555301129 · 2TIC")
            st.divider()
            st.write("**Teknologi**")
            st.write("Python · Streamlit · Git")
            st.link_button("Buka proyek di GitHub", "https://github.com/RakhaAnakIT/MatrixCrypt", width="stretch")
            st.caption("Akses repositori privat memerlukan izin.")

    st.info("Gunakan pesan latihan tanpa data sensitif. Aplikasi hanya memproses huruf A–Z. Spasi, angka, tanda baca, dan kapitalisasi asli tidak dipertahankan.")
