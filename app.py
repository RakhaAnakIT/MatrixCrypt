from pathlib import Path
import streamlit as st
from views.dashboard import tampilkan_dashboard
from views.encryption import tampilkan_enkripsi
from views.decryption import tampilkan_dekripsi
from views.about import tampilkan_tentang

# Konfigurasi halaman website
st.set_page_config(
    page_title="MatrixCrypt",
    page_icon=":material/security:",
    layout="wide",
    initial_sidebar_state="auto"
)

# Muat tampilan di semua halaman, termasuk saat dijalankan dari folder lain.
st.html(Path(__file__).parent / "assets" / "style.css")

ikon = {"Dashboard": "dashboard", "Enkripsi": "lock", "Dekripsi": "lock_open", "Tentang": "info"}

# Membuat dan Mengatur Sidebar
with st.sidebar:
    st.markdown("## :material/security: MatrixCrypt")
    st.caption("Laboratorium Aljabar Matriks")

    st.divider()

    menu = st.radio(
        "Menu Utama",
        list(ikon),
        format_func=lambda nama: f":material/{ikon[nama]}:  {nama}",
        key="menu"
    )

    st.divider()

    st.write("**M. Rakha**")
    st.caption("2555301129 | 2TIC")

# Navigasi halaman di sidebar
if menu == "Dashboard":
    tampilkan_dashboard()

elif menu == "Enkripsi":
    tampilkan_enkripsi()

elif menu == "Dekripsi":
    tampilkan_dekripsi()

elif menu == "Tentang":
    tampilkan_tentang()
