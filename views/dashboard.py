from base64 import b64encode
from pathlib import Path
import streamlit as st


def buka_menu(nama):
    # Tombol dashboard dan pilihan sidebar menggunakan nilai yang sama.
    st.session_state.menu = nama


def tampilkan_dashboard():
    # Sisipkan gambar lokal agar banner bisa tampil tanpa internet.
    aset = Path(__file__).parent.parent / "assets"
    banner = (aset / "banner.html").read_text(encoding="utf-8")
    gambar = b64encode((aset / "perisai.svg").read_bytes()).decode("ascii")
    st.html(banner.replace("PERISAI", gambar))

    # Tiga informasi utama algoritma.
    metode, ukuran, modulus = st.columns(3)
    metode.metric(":material/hub: Algoritma", "Hill Cipher", border=True)
    ukuran.metric(":material/grid_view: Matriks kunci", "2 × 2", border=True)
    modulus.metric(":material/functions: Modulus", "26", border=True)

    st.subheader("Mulai simulasi")
    kiri, kanan = st.columns(2)
    with kiri.container(border=True, key="kartu_enkripsi", height="stretch"):
        st.subheader(":material/lock: Enkripsi")
        st.write("Ubah pesan asli menjadi teks tersandi dan ikuti perhitungan setiap blok.")
        st.button("Buka Enkripsi", icon=":material/arrow_forward:",
                  on_click=buka_menu, args=("Enkripsi",), width="stretch")

    with kanan.container(border=True, key="kartu_dekripsi", height="stretch"):
        st.subheader(":material/lock_open: Dekripsi")
        st.write("Kembalikan teks tersandi ke pesan asal menggunakan matriks kunci yang sama.")
        st.button("Buka Dekripsi", icon=":material/arrow_forward:",
                  on_click=buka_menu, args=("Dekripsi",), width="stretch")

    st.caption("Dasar matriks dan determinan dibahas di kedua menu. Untuk OBE, SPL, dan eigen, buka Dekripsi → Eksplorasi Matematis.")
