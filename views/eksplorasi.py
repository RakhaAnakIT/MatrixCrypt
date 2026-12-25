from fractions import Fraction
from math import sqrt, isclose

import streamlit as st
from modules.matrix import kali_matriks, modulo_vektor


def tampilkan_eksplorasi(kunci, invers_mod):
    with st.expander("📐 Eksplorasi Matematis"):
        st.caption("Ubah angka pada Matriks Kunci untuk mencoba contoh lain. Pesan boleh kosong.")
        obe, spl, eigen = st.tabs(["OBE", "SPL", "Eigen"])
        with obe:
            invers_real = tampilkan_obe(kunci, invers_mod)
        with spl:
            tampilkan_spl(kunci, invers_real, invers_mod)
        with eigen:
            tampilkan_eigen(kunci)


def tampilkan_obe(kunci, invers_mod):
    st.write("**Operasi Baris Elementer**")
    st.write("Ubah sisi kiri menjadi matriks identitas. Sisi kanan akan menjadi invers real.")
    # Fraction menjaga hasil pembagian tetap dalam bentuk pecahan.
    (a, b), (c, d) = kunci
    baris = [list(map(Fraction, [a, b, 1, 0])), list(map(Fraction, [c, d, 0, 1]))]

    def langkah(judul):
        st.caption(judul)
        teks = [f"{x} & {y} & {p} & {q}" for x, y, p, q in baris]
        st.latex(r"\left[\begin{array}{cc|cc}" + r"\\".join(teks) + r"\end{array}\right]")

    langkah("Mulai dengan K di kiri dan identitas di kanan.")
    for i in range(2):
        j = 1 - i  # Baris lainnya
        if baris[i][i] == 0:
            if i == 1 or baris[j][i] == 0:
                st.warning("Matriks singular. Tidak ada invers real.")
                return None
            baris[i], baris[j] = baris[j], baris[i]
            langkah("Tukar baris 1 dan 2 agar pembagi tidak nol.")

        pembagi = baris[i][i]
        if pembagi != 1:
            baris[i] = [x / pembagi for x in baris[i]]
            langkah(f"Bagi baris {i+1} dengan {pembagi} agar elemen diagonal menjadi 1.")

        faktor = baris[j][i]
        if faktor != 0:
            baris[j] = [x - faktor*y for x, y in zip(baris[j], baris[i])]
            langkah(f"R{j+1} ← R{j+1} − ({faktor}) × R{i+1}")

    st.write("Invers real boleh berisi pecahan. Invers modulo 26 memakai bilangan bulat 0–25.")
    if invers_mod is None:
        st.info("K punya invers real, tetapi tidak punya invers modulo 26.")
    else:
        (p, q), (r, s) = invers_mod
        st.latex(rf"K^{{-1}} \equiv \begin{{bmatrix}}{p}&{q}\\{r}&{s}\end{{bmatrix}}\pmod{{26}}")
    return [baris[0][2:], baris[1][2:]]


def tampilkan_spl(kunci, invers_real, invers_mod):
    st.write("**Sistem Persamaan Linear**")
    st.write("Cari x dan y untuk contoh tetap ZI (25 dan 8) dengan matriks kunci di atas.")
    (a, b), (c, d) = kunci
    target = [[25], [8]]
    st.latex(rf"\begin{{cases}}({a})x+({b})y=25\\({c})x+({d})y=8\end{{cases}}")
    if invers_real is not None:
        [[x], [y]] = kali_matriks(invers_real, target)
        st.write(f"**Bilangan real** · Solusi tunggal, x = {x} dan y = {y}.")
    elif any([a,b,c,d]) and 8*a == 25*c and 8*b == 25*d:
        st.write("**Bilangan real** · Tak hingga banyak solusi.")
    else:
        st.write("**Bilangan real** · Tidak ada solusi.")

    st.write("**Modulo 26** · Kedua hasil cukup memiliki sisa pembagian 25 dan 8.")
    if invers_mod is None:
        st.info("Tanpa invers modular, solusi tunggal tidak tersedia. Coba kunci yang valid.")
        return
    [[x], [y]] = modulo_vektor(kali_matriks(invers_mod, target))
    st.latex(rf"x={x},\quad y={y}\pmod{{26}}")
    st.write(f"Cek baris 1 dan 2 dengan memasukkan kembali x dan y.")
    st.latex(rf"{a*x+b*y}\bmod 26=25,\qquad {c*x+d*y}\bmod 26=8")


def tampilkan_eigen(kunci):
    st.write("**Nilai dan vektor eigen pada bilangan real**")
    st.write("Cari vektor tak nol yang setelah dikalikan K sama dengan kelipatan vektor itu sendiri.")
    st.latex(r"Kv=\lambda v,\qquad \lambda^2-(a+d)\lambda+(ad-bc)=0")
    (a, b), (c, d) = kunci
    delta = (a+d)**2 - 4*(a*d-b*c)
    if delta < 0:
        st.info("Diskriminan negatif. Matriks ini tidak punya nilai eigen real.")
        return
    nilai = [(a+d+sqrt(delta))/2]
    if delta > 0:
        nilai.append((a+d-sqrt(delta))/2)
    for lam in nilai:
        # Pilih vektor yang memenuhi (K − λI)v = 0.
        if b != 0:
            x, y = b, lam-a
        elif c != 0:
            x, y = lam-d, c
        elif lam == a:
            x, y = 1, 0
        else:
            x, y = 0, 1
        kiri = [a*x+b*y, c*x+d*y]
        kanan = [lam*x, lam*y]
        st.latex(rf"\lambda\approx {lam:.5g},\quad v=\begin{{bmatrix}}{x:.5g}\\{y:.5g}\end{{bmatrix}}")
        st.caption(f"Kv = ({kiri[0]:.5g}, {kiri[1]:.5g}) · λv = ({kanan[0]:.5g}, {kanan[1]:.5g})")
        if all(isclose(p, q, abs_tol=1e-8) for p, q in zip(kiri, kanan)):
            st.success("Terverifikasi. Kv dan λv sama dalam batas pembulatan.")
        else:
            st.warning("Hasil berbeda di luar batas pembulatan.")
