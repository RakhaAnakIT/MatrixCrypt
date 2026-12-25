import streamlit as st

st.title("MatrixCrypt")
st.write("Belajar matriks 2 × 2 dengan Python")

pesan = st.text_input("Ketik pesan contoh", "RAKHA")
st.write("Jumlah karakter termasuk spasi", len(pesan))
