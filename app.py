import streamlit as st
from views.dashboard import tampilkan_dashboard
from views.encryption import tampilkan_enkripsi
from views.decryption import tampilkan_dekripsi

# Konfigurasi halaman website
st.set_page_config(
    page_title="MatrixCrypt",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Membuat dan Mengatur Sidebar
with st.sidebar:
    st.title("🔐 MatrixCrypt")
    st.caption("Hill Cipher Application")

    st.divider()

    menu = st.radio(
        "Menu Utama",
        ["Dashboard", "Enkripsi", "Dekripsi",
         "Pembelajaran", "Tentang"]
    )

    st.divider()

    st.write("M. Rakha")
    st.caption("2555301129 | 2TIC")

# Navigasi halaman di sidebar
if menu == "Dashboard":
    tampilkan_dashboard()

elif menu == "Enkripsi":
    tampilkan_enkripsi()

elif menu == "Dekripsi":
    tampilkan_dekripsi()

elif menu == "Pembelajaran":
    st.title("Pembelajaran Aljabar Matriks")

elif menu == "Tentang":
    st.title("Tentang MatrixCrypt")