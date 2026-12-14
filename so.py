
import streamlit as st
import sympy as sp
import pandas as pd

# Konfigurasi halaman
st.set_page_config(
    page_title="Kalkulator Arus Listrik",
    page_icon="⚡",
    layout="centered"
)

st.title("⚡ Kalkulator Arus Listrik")
st.caption("Pengecekan Sistem Persamaan Linear menggunakan Gauss-Jordan")

st.divider()

# Matriks koefisien
A = sp.Matrix([
    [5, -2,  0,  0],
    [-2, 9, -3,  0],
    [0, -3, 10, -2],
    [0,  0, -2,  6]
])

# Matriks konstanta
b = sp.Matrix([
    [10],
    [0],
    [0],
    [0]
])

# Matriks augmented
augmented = A.row_join(b)

# Menghitung RREF
rref_matrix, pivot_columns = augmented.rref()

# Menghitung solusi eksak
solution = A.LUsolve(b)

# Solusi yang ingin diperiksa
expected = sp.Matrix([
    [sp.Rational(2250, 1013)],
    [sp.Rational(560, 1013)],
    [sp.Rational(180, 1013)],
    [sp.Rational(60, 1013)]
])

# Header
st.subheader("1. Matriks Augmented")

st.latex(
    r"[A \mid b] = " + sp.latex(augmented)
)

st.divider()

# Hasil RREF
st.subheader("2. Hasil Eliminasi Gauss-Jordan")

st.latex(
    r"\operatorname{RREF}([A \mid b]) = "
    + sp.latex(rref_matrix)
)

st.divider()

# Hasil arus
st.subheader("3. Hasil Arus Tiap Loop")

data = []

for i in range(4):
    data.append({
        "Loop": f"I{i+1}",
        "Nilai Eksak": str(solution[i]),
        "Nilai Desimal (A)": f"{float(solution[i]):.4f}"
    })

df = pd.DataFrame(data)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

st.divider()

# Pengecekan jawaban
st.subheader("4. Verifikasi Jawaban")

is_correct = all(
    sp.simplify(solution[i] - expected[i]) == 0
    for i in range(4)
)

# Mengecek apakah solusi memenuhi sistem persamaan
residual = A * solution - b

is_valid = all(value == 0 for value in residual)

if is_correct and is_valid:
    st.success("Hasil perhitungan BENAR!")
    st.write("Solusi sesuai dengan jawaban yang diberikan.")
    st.write("Seluruh persamaan matriks terpenuhi.")
else:
    st.error("Terdapat ketidaksesuaian pada hasil perhitungan.")

# Menampilkan residual
st.write("**Hasil pengecekan residual (A × I - b):**")
st.latex(sp.latex(residual))

if is_valid:
    st.success("Residual = 0, sehingga solusi memenuhi sistem persamaan.")

# Ringkasan
st.divider()
st.subheader("5. Kesimpulan")

st.write(
    "Berdasarkan perhitungan menggunakan metode Gauss-Jordan, "
    "diperoleh nilai arus listrik sebagai berikut:"
)

for i in range(4):
    st.write(
        f"I{i+1} = {solution[i]} A "
        f"≈ {float(solution[i]):.4f} A"
    )
