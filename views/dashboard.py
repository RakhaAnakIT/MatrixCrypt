import streamlit as st

def tampilkan_dashboard():
    st.title("Dashboard")
    st.write("Selamat datang di MatrixCrypt!")

    # Kartu informasi
    kolom1, kolom2, kolom3 = st.columns(3)
    
    with kolom1:
            st.metric("🔐 Algoritma", "Hill Cipher", border=True)
    
    with kolom2:
            st.metric("▦ Matriks Kunci", "2 × 2", border=True)
    
    with kolom3:
            st.metric("🔢 Modulus", "26", border=True)
    
    # Deskripsi aplikasi
    st.divider()
    
    st.subheader("Tentang MatrixCrypt")
    
    st.write("""
        MatrixCrypt merupakan aplikasi pembelajaran
        kriptografi klasik menggunakan algoritma Hill Cipher
        berbasis matriks 2 × 2.
    
        Aplikasi ini membantu pengguna memahami penerapan
        Aljabar Matriks dalam proses enkripsi dan dekripsi
        pesan teks.
        """)
    
        # Membuat Fitur utama
    st.subheader("Fitur Utama")
    
    kiri, kanan = st.columns(2)
    
    with kiri:
            with st.container(border=True):
                st.subheader("🔒 Enkripsi")
                st.write(
                    "Mengubah pesan asli (Plaintext) "
                    "menjadi pesan tersandi (Ciphertext)."
                )
    
    with kanan:
            with st.container(border=True):
                st.subheader("🔓 Dekripsi")
                st.write(
                    "Mengembalikan pesan tersandi (Ciphertext) "
                    "menjadi pesan asli (Plaintext)."
                )
    
        # Materi Aljabar Matriks
    st.subheader("📚 Materi Aljabar Matriks")
    
    materi1, materi2, materi3, materi4 = st.columns(4)
    
    with materi1:
            st.info("Dasar Matriks")
    
    with materi2:
            st.info("Determinan")
    
    with materi3:
            st.info("OBE")
    
    with materi4:
            st.info("SPL")