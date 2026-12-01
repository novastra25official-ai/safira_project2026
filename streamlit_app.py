import streamlit as st
import pandas as pd
import numpy as np
import altair as alt

st.set_page_config(
    page_title="DPPH Calculator",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 DPPH Antioxidant Calculator")
st.header("Project Safira 2026")
st.write("Praktik Logika dan Pemrograman Komputer")

st.divider()

st.sidebar.header("Identitas Sampel")

sampel = st.sidebar.text_input(
    "Nama sampel",
    "Ekstrak daun iler"
)

pelarut = st.sidebar.selectbox(
    "Jenis pelarut",
    ["Etanol", "Etil asetat", "n-Heksana", "Lainnya"]
)

st.header("1. Input Data Penelitian")

kontrol = st.number_input(
    "Absorbansi kontrol DPPH",
    min_value=0.0001,
    value=0.8000,
    format="%.4f"
)

st.caption("Data awal berikut hanya contoh simulasi. Silakan ubah.")

data = pd.DataFrame({
    "Konsentrasi (ppm)": [20.0, 40.0, 60.0, 80.0, 100.0],
    "Absorbansi 1": [0.64, 0.48, 0.32, 0.16, 0.08],
    "Absorbansi 2": [0.65, 0.49, 0.33, 0.17, 0.09],
    "Absorbansi 3": [0.63, 0.47, 0.31, 0.15, 0.07],
    "Blanko sampel": [0.0] * 5
})

df = st.data_editor(
    data,
    num_rows="dynamic",
    use_container_width=True
)

st.header("2. Persentase Inhibisi")

st.latex(
    r"\%I=\frac{A_k-A_s}{A_k}\times100"
)

kolom = [
    "Konsentrasi (ppm)",
    "Absorbansi 1",
    "Absorbansi 2",
    "Absorbansi 3",
    "Blanko sampel"
]

df = df[kolom].apply(pd.to_numeric, errors="coerce")

if df.isna().any().any():
    st.error("Lengkapi seluruh data numerik.")
    st.stop()

if (df < 0).any().any():
    st.error("Data tidak boleh bernilai negatif.")
    st.stop()

df["Rata-rata Absorbansi"] = df[
    ["Absorbansi 1", "Absorbansi 2", "Absorbansi 3"]
].mean(axis=1)

df["Absorbansi Terkoreksi"] = (
    df["Rata-rata Absorbansi"] - df["Blanko sampel"]
)

df["Inhibisi (%)"] = (
    (kontrol - df["Absorbansi Terkoreksi"])
    / kontrol
) * 100

st.dataframe(
    df.round(4),
    use_container_width=True
)

if ((df["Inhibisi (%)"] < 0) |
    (df["Inhibisi (%)"] > 100)).any():
    st.warning("Inhibisi di luar 0-100%. Periksa pengukuran.")

st.header("3. Regresi Linear dan IC50")

x = df["Konsentrasi (ppm)"].to_numpy()
y = df["Inhibisi (%)"].to_numpy()

if len(np.unique(x)) < 3:
    st.error("Masukkan minimal tiga konsentrasi berbeda.")
    st.stop()

m, b = np.polyfit(x, y, 1)

prediksi = m * x + b

ss_res = np.sum((y - prediksi) ** 2)
ss_tot = np.sum((y - np.mean(y)) ** 2)

r2 = 1 - ss_res / ss_tot if ss_tot > 0 else np.nan

st.latex(r"y=mx+b")
st.write(f"Persamaan regresi: y = {m:.4f}x {b:+.4f}")
st.latex(r"IC_{50}=\frac{50-b}{m}")

c1, c2, c3 = st.columns(3)

c1.metric("Slope", f"{m:.4f}")
c2.metric("Intercept", f"{b:.4f}")
c3.metric("R²", f"{r2:.4f}")

ic50 = (50 - b) / m if m > 0 else np.nan

valid = (
    m > 0
    and np.isfinite(ic50)
    and min(y) <= 50 <= max(y)
    and min(x) <= ic50 <= max(x)
)

if valid:
    st.success(f"Estimasi IC50 = {ic50:.2f} ppm")
else:
    st.warning(
        "IC50 belum dapat dilaporkan secara layak. "
        "Periksa tren dan rentang inhibisi 50%."
    )

st.header("4. Grafik Aktivitas Antioksidan")

grafik_data = pd.DataFrame({
    "Konsentrasi": x,
    "Inhibisi": y,
    "Regresi": prediksi
}).sort_values("Konsentrasi")

titik = alt.Chart(grafik_data).mark_circle(
    size=90,
    color="blue"
).encode(
    x=alt.X("Konsentrasi:Q", title="Konsentrasi (ppm)"),
    y=alt.Y("Inhibisi:Q", title="Inhibisi (%)"),
    tooltip=["Konsentrasi", "Inhibisi"]
)

garis = alt.Chart(grafik_data).mark_line(
    color="green"
).encode(
    x="Konsentrasi:Q",
    y="Regresi:Q"
)

batas = alt.Chart(
    pd.DataFrame({"Batas": [50]})
).mark_rule(
    color="red",
    strokeDash=[5, 5]
).encode(y="Batas:Q")

st.altair_chart(
    titik + garis + batas,
    use_container_width=True
)

st.header("5. Unduh Hasil Analisis")

df["Nama Sampel"] = sampel
df["Pelarut"] = pelarut
df["Slope"] = m
df["Intercept"] = b
df["R2"] = r2
df["IC50 (ppm)"] = ic50 if valid else np.nan

st.download_button(
    "Download Hasil DPPH (CSV)",
    df.to_csv(index=False).encode("utf-8-sig"),
    file_name="hasil_analisis_dpph.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "DPPH Antioxidant Calculator | Project Safira 2026"
)
