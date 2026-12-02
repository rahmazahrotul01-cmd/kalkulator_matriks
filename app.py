import streamlit as st
import numpy as np

# Konfigurasi Halaman
st.set_page_config(
    page_title="Kalkulator Matriks Dinamis",
    page_icon="🧮",
    layout="wide"
)

st.title("🧮 Kalkulator Matriks Dinamis (Semua Ordo)")
st.write("Aplikasi untuk menghitung operasi matriks dengan ordo yang dapat diatur secara bebas.")

st.divider()

# Pengaturan Ordo Matriks A dan B
col_dim1, col_dim2 = st.columns(2)

with col_dim1:
    st.markdown("### Dimensi Matriks A")
    baris_a = st.number_input("Jumlah Baris Matriks A:", min_value=1, max_value=10, value=2, step=1, key="r_a")
    kolom_a = st.number_input("Jumlah Kolom Matriks A:", min_value=1, max_value=10, value=2, step=1, key="c_a")

with col_dim2:
    st.markdown("### Dimensi Matriks B")
    baris_b = st.number_input("Jumlah Baris Matriks B:", min_value=1, max_value=10, value=2, step=1, key="r_b")
    kolom_b = st.number_input("Jumlah Kolom Matriks B:", min_value=1, max_value=10, value=2, step=1, key="c_b")

# Fungsi Membuat Input Elemen Matriks
def input_matriks(nama, baris, kolom):
    st.subheader(f"Input Elemen Matriks {nama} ({baris} × {kolom})")
    matriks_list = []
    for i in range(baris):
        cols = st.columns(kolom)
        baris_elemen = []
        for j in range(kolom):
            with cols[j]:
                nilai = st.number_input(
                    f"{nama}[{i+1},{j+1}]",
                    value=0.0,
                    key=f"{nama}_{i}_{j}"
                )
                baris_elemen.append(nilai)
        matriks_list.append(baris_elemen)
    return np.array(matriks_list)

col_mat1, col_mat2 = st.columns(2)
with col_mat1:
    matriks_a = input_matriks("A", baris_a, kolom_a)
with col_mat2:
    matriks_b = input_matriks("B", baris_b, kolom_b)

st.divider()

st.subheader("Pilih Operasi Matriks")
operasi = st.selectbox(
    "Operasi yang ingin dilakukan:",
    [
        "Penjumlahan (A + B)",
        "Pengurangan (A - B)",
        "Perkalian (A × B)",
        "Transpose Matriks A",
        "Determinan Matriks A",
        "Invers Matriks A"
    ]
)

hitung = st.button("Hitung", use_container_width=True)

# Proses Perhitungan Berdasarkan Operasi yang Dipilih
if hitung:
    st.divider()
    st.subheader("Hasil Perhitungan")

    if operasi == "Penjumlahan (A + B)":
        if matriks_a.shape == matriks_b.shape:
            hasil = matriks_a + matriks_b
            st.success("Hasil Penjumlahan (A + B):")
            st.write(hasil)
        else:
            st.error(f"Penjumlahan gagal: Dimensi matriks tidak sama. Matriks A ({baris_a}×{kolom_a}) vs Matriks B ({baris_b}×{kolom_b}).")

    elif operasi == "Pengurangan (A - B)":
        if matriks_a.shape == matriks_b.shape:
            hasil = matriks_a - matriks_b
            st.success("Hasil Pengurangan (A - B):")
            st.write(hasil)
        else:
            st.error(f"Pengurangan gagal: Dimensi matriks tidak sama. Matriks A ({baris_a}×{kolom_a}) vs Matriks B ({baris_b}×{kolom_b}).")

    elif operasi == "Perkalian (A × B)":
        if kolom_a == baris_b:
            hasil = np.dot(matriks_a, matriks_b)
            st.success(f"Hasil Perkalian (A × B) berordo {baris_a}×{kolom_b}:")
            st.write(hasil)
        else:
            st.error(f"Perkalian gagal: Syarat perkalian tidak terpenuhi. Jumlah kolom A ({kolom_a}) harus sama dengan jumlah baris B ({baris_b}).")

    elif operasi == "Transpose Matriks A":
        hasil = matriks_a.T
        st.success(f"Hasil Transpose Matriks A berordo ({kolom_a}×{baris_a}):")
        st.write(hasil)

    elif operasi == "Determinan Matriks A":
        if baris_a == kolom_a:
            det = np.linalg.det(matriks_a)
            st.success(f"Determinan Matriks A ({baris_a}×{kolom_a}):")
            st.write(round(float(det), 4))
        else:
            st.error(f"Determinan gagal: Matriks A bukan matriks persegi (ordo saat ini: {baris_a}×{kolom_a}).")

    elif operasi == "Invers Matriks A":
        if baris_a == kolom_a:
            det = np.linalg.det(matriks_a)
            if abs(det) < 1e-10:
                st.error("Matriks A bersifat singular (determinan = 0), sehingga tidak memiliki invers.")
            else:
                inv = np.linalg.inv(matriks_a)
                st.success("Invers Matriks A:")
                st.write(np.round(inv, 4))
        else:
            st.error(f"Invers gagal: Matriks A bukan matriks persegi (ordo saat ini: {baris_a}×{kolom_a}).")
else:
    st.info("Tentukan dimensi matriks, isi nilai elemennya, lalu klik tombol Hitung.")

st.divider()
st.caption("Aplikasi Kalkulator Matriks Dinamis Berbasis Web Menggunakan Python & Streamlit")
