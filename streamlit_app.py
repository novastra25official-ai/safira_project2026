import streamlit as st
from textwrap import dedent
import re
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from io import BytesIO
from datetime import datetime

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ANTIOX LAB | Research Platform",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PREMIUM WEBSITE DESIGN
# ==========================================

def clean_html(value):
    # HTML only: strip indentation and blank lines to prevent Markdown code blocks.
    return "".join(line.strip() + " " for line in value.splitlines()).strip()



st.markdown(clean_html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #080F1C;
    color: #E2E8F0;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

[data-testid="stSidebar"] {
    background: #101B2D;
    border-right: 1px solid #263449;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stMetric"] {
    background: #132033;
    border: 1px solid #294154;
    padding: 22px;
    border-radius: 18px;
}

[data-testid="stMetricValue"] {
    color: #5EEAD4;
}

h1, h2, h3 {
    color: #F1F5F9 !important;
}

.hero {
    padding: clamp(20px, 4vw, 42px);
    border-radius: 25px;
    background: linear-gradient(
        120deg, #102A43, #115E59, #102235
    );
    border: 1px solid #287A73;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: clamp(28px, 4vw, 46px);
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #B8DDD9;
    font-size: 17px;
    line-height: 1.7;
}

.tag {
    display: inline-block;
    background: #164E63;
    color: #99F6E4;
    padding: 7px 15px;
    border-radius: 30px;
    font-size: 12px;
    letter-spacing: 2px;
}

.feature-card {
    background: #132033;
    padding: 25px;
    border: 1px solid #294154;
    border-radius: 18px;
    min-height: 180px;
    margin-bottom: 15px;
}

.feature-card h3 {
    color: #5EEAD4 !important;
}

.feature-card p {
    color: #A6B7CC;
    line-height: 1.7;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg,#0D9488,#059669);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 22px;
    font-weight: 600;
    width: 100%;
}

.footer {
    text-align: center;
    color: #8496AC;
    padding: 30px;
    border-top: 1px solid #263449;
    margin-top: 40px;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

[data-testid="stSidebar"] { width: 290px; }
.hero { overflow-wrap: anywhere; }
.hero h1 { line-height: 1.15; }
@media (max-width: 700px) {
  .block-container { padding-left: 1rem; padding-right: 1rem; }
  .hero { padding: 22px 18px; border-radius: 16px; }
  .feature-card { min-height: auto; }
  [data-testid="stMetric"] { padding: 12px; }
}
</style>
"""), unsafe_allow_html=True)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

brand = st.sidebar.empty()
brand.markdown(clean_html("""
<h1 style="color:#5EEAD4;font-size:32px;">
🧬 ANTIOX LAB
</h1>
<p style="color:#94A3B8;">
Scientific Research Platform
</p>
"""), unsafe_allow_html=True)

st.sidebar.divider()
bahasa = st.sidebar.selectbox(
    "🌐 Language / Bahasa",
    ["English", "Bahasa Indonesia"]
)

indo = bahasa == "Bahasa Indonesia"

def tr(en, idn):
    return idn if indo else en

brand.markdown(clean_html(f'''<h1 style="font-size:28px">🧬 ANTIOX LAB</h1><p style="color:#94A3B8">{tr("Scientific Research Platform", "Platform Penelitian Ilmiah")}</p>'''), unsafe_allow_html=True)


# Display labels only; exported template headers remain stable.
COLUMN_ID = {"Concentration (ppm)": "Konsentrasi (ppm)", "Absorbance 1": "Absorbansi 1", "Absorbance 2": "Absorbansi 2", "Absorbance 3": "Absorbansi 3", "Sample Blank": "Blanko sampel", "Mean Absorbance": "Rata-rata absorbansi", "SD Absorbance": "SD absorbansi", "Corrected Absorbance": "Absorbansi terkoreksi", "Inhibition (%)": "Inhibisi (%)", "SD Inhibition (%)": "SD inhibisi (%)", "Concentration": "Konsentrasi", "Absorbance": "Absorbansi", "Parameter": "Parameter", "Value": "Nilai"}
def labels(df):
    return {k: tr(k, COLUMN_ID.get(k, k)) for k in df.columns}

st.sidebar.divider()


terjemahan = {
    "🏠 Home": "🏠 Beranda",
    "🧪 DPPH Analysis": "🧪 Analisis DPPH",
    "🔬 FRAP Analysis": "🔬 Analisis FRAP",
    "📚 Methodology": "📚 Metodologi",
    "👩‍🔬 About Project": "👩‍🔬 Tentang Proyek"
}

def navigate(page):
    st.session_state["navigation"] = page

menu = st.sidebar.radio(
    "RUANG PENELITIAN" if indo else "RESEARCH WORKSPACE",
    list(terjemahan.keys()),
    format_func=lambda x: terjemahan[x] if indo else x,
    key="navigation"
)


st.sidebar.divider()

st.sidebar.caption(tr('SYSTEM STATUS', 'STATUS SISTEM'))
st.sidebar.success(tr('● Platform Online', '● Platform Aktif'))
st.sidebar.caption("VERSION 3.1")
st.sidebar.caption("Safira Research Project 2026")

# ==========================================
# HOME PAGE
# ==========================================

if menu == "🏠 Home":

    st.markdown(clean_html(f"""
    <div class="hero">
        <span class="tag">
        {"PLATFORM PENELITIAN ILMIAH" if indo else "SCIENTIFIC RESEARCH PLATFORM"}
        </span>

        <h1>
        {"Jelajahi Kekuatan Antioksidan." if indo else "Discover the Power of Antioxidants."}
        </h1>

        <p>
        {"Platform analisis aktivitas antioksidan untuk penelitian kimia, bahan alam, dan laboratorium." if indo else "Advanced antioxidant activity analysis for chemistry, natural products, and laboratory research."}
        </p>

        <p>
        {"Pengolahan Data • Analisis • Penelitian Ilmiah" if indo else "Data Processing • Analysis • Scientific Research"}
        </p>
    </div>
    """), unsafe_allow_html=True)


    a, b, c = st.columns(3)
    a.metric("Metode Analisis" if indo else "Analytical Methods", "02")
    b.metric("Halaman" if indo else "Pages", "05")
    c.metric("Versi Platform" if indo else "Platform Version", "3.1")


    st.subheader(tr('Explore Research Tools', 'Jelajahi Alat Penelitian'))

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(clean_html(tr('\n        <div class="feature-card">\n        <h3>🧪 DPPH Analysis</h3>\n        <p>Calculate radical scavenging activity,\n        percentage inhibition, regression,\n        and IC50 values.</p>\n        </div>\n        ', '\n        <div class="feature-card">\n        <h3>🧪 Analisis DPPH</h3>\n        <p>Hitung aktivitas penangkapan radikal, persentase inhibisi, regresi, dan IC50.</p>\n        </div>\n        ')), unsafe_allow_html=True)

    with col2:
        st.markdown(clean_html(tr('\n        <div class="feature-card">\n        <h3>🔬 FRAP Analysis</h3>\n        <p>Evaluate ferric reducing antioxidant\n        power using standard calibration\n        and absorbance measurements.</p>\n        </div>\n        ', '\n        <div class="feature-card">\n        <h3>🔬 Analisis FRAP</h3>\n        <p>Evaluasi daya reduksi antioksidan melalui kalibrasi standar dan pengukuran absorbansi.</p>\n        </div>\n        ')), unsafe_allow_html=True)

    with col3:
        st.markdown(clean_html(tr('\n        <div class="feature-card">\n        <h3>📊 Research Reports</h3>\n        <p>Generate interactive graphs,\n        statistical calculations, and\n        downloadable research data.</p>\n        </div>\n        ', '\n        <div class="feature-card">\n        <h3>📊 Laporan Penelitian</h3>\n        <p>Buat grafik interaktif, perhitungan statistik, dan unduh data penelitian.</p>\n        </div>\n        ')), unsafe_allow_html=True)

    nav1, nav2, nav3 = st.columns(3)
    nav1.button(tr("Open DPPH", "Buka DPPH"), key="home_dpph", on_click=navigate, args=("🧪 DPPH Analysis",))
    nav2.button(tr("Open FRAP", "Buka FRAP"), key="home_frap", on_click=navigate, args=("🔬 FRAP Analysis",))
    nav3.button(tr("View methodology", "Lihat metodologi"), key="home_method", on_click=navigate, args=("📚 Methodology",))

    st.info(
        tr('Select an analytical method from the navigation menu to begin your research.', 'Pilih metode analisis dari menu navigasi untuk memulai penelitian.')
    )

# ==========================================
# DPPH ANALYSIS
# ==========================================

elif menu == "🧪 DPPH Analysis":

    st.markdown(clean_html(tr('\n    <div class="hero">\n    <span class="tag">METHOD 01 / DPPH</span>\n    <h1>DPPH Antioxidant Analysis</h1>\n    <p>Free Radical Scavenging Activity Calculator</p>\n    </div>\n    ', '\n    <div class="hero">\n    <span class="tag">METODE 01 / DPPH</span>\n    <h1>Analisis Antioksidan DPPH</h1>\n    <p>Kalkulator Aktivitas Penangkapan Radikal Bebas</p>\n    </div>\n    ')), unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs([
        tr('01 — Sample Data', '01 — Data Sampel'),
        tr('02 — Analysis Results', '02 — Hasil Analisis'),
        tr('03 — Export Report', '03 — Ekspor Laporan')
    ])

    with tab1:

        st.subheader(tr('Sample Information', 'Informasi Sampel'))

        c1, c2 = st.columns(2)

        with c1:
            sampel = st.text_input(
                tr('Sample name', 'Nama sampel'),
                "Ekstrak daun iler"
            )

            pelarut = st.selectbox(
                tr('Extraction solvent', 'Pelarut ekstraksi'),
                [
                    "Etanol",
                    "Etil asetat",
                    "n-Heksana",
                    "Metanol",
                    "Lainnya"
                ]
            )

        with c2:

            peneliti = st.text_input(
                tr('Researcher name', 'Nama peneliti'),
                "Safira"
            )

            kontrol = st.number_input(
                tr('DPPH control absorbance', 'Absorbansi kontrol DPPH'),
                min_value=0.0001,
                value=0.8000,
                format="%.4f"
            )

        st.subheader(tr('Experimental Data', 'Data Percobaan'))

        st.caption(
            tr('Default values are simulated data. Replace them with actual measurements.', 'Data bawaan adalah simulasi. Ganti dengan hasil pengukuran sebenarnya.')
        )

        contoh = pd.DataFrame({
            "Concentration (ppm)": [
                20., 40., 60., 80., 100.
            ],
            "Absorbance 1": [
                .64, .48, .32, .16, .08
            ],
            "Absorbance 2": [
                .65, .49, .33, .17, .09
            ],
            "Absorbance 3": [
                .63, .47, .31, .15, .07
            ],
            "Sample Blank": [
                0., 0., 0., 0., 0.
            ]
        })

        st.download_button(tr("Download input template (CSV)", "Unduh template input (CSV)"), contoh.to_csv(index=False).encode("utf-8-sig"), "DPPH_template.csv", "text/csv")

        sumber = st.radio(
            tr('Data source', 'Sumber data'),
            ["Manual Input", "Upload Excel"],
            horizontal=True,
            format_func=lambda x: tr(x, {"Manual Input":"Input Manual", "Upload Excel":"Unggah Excel"}[x])
        )

        if sumber == "Upload Excel":

            upload = st.file_uploader(
                tr('Upload research data', 'Unggah data penelitian'),
                type=["xlsx", "csv"]
            )

            if upload is not None:
                try:
                    if upload.name.endswith(".csv"):
                        contoh = pd.read_csv(upload)
                    else:
                        contoh = pd.read_excel(upload)
                except Exception:
                    st.error(tr('Unable to read file.', 'File tidak dapat dibaca.'))
                    st.stop()

        df = st.data_editor(
            contoh,
            column_config=labels(contoh),
            num_rows="dynamic",
            use_container_width=True
        )

    kolom = [
        "Concentration (ppm)",
        "Absorbance 1",
        "Absorbance 2",
        "Absorbance 3",
        "Sample Blank"
    ]

    if not all(k in df.columns for k in kolom):
        st.error(tr('Column names must match the template.', 'Nama kolom harus sesuai template.'))
        st.stop()

    df = df[kolom].apply(
        pd.to_numeric,
        errors="coerce"
    )

    if df.empty or df.isna().any().any():
        st.error(tr('Complete all numerical data.', 'Lengkapi seluruh data numerik.'))
        st.stop()

    if not np.isfinite(df.to_numpy()).all():
        st.error(tr('Invalid numerical values.', 'Nilai numerik tidak valid.'))
        st.stop()

    if (df < 0).any().any():
        st.error(tr('Negative input values are invalid.', 'Input negatif tidak valid.'))
        st.stop()

    df["Mean Absorbance"] = df[
        [
            "Absorbance 1",
            "Absorbance 2",
            "Absorbance 3"
        ]
    ].mean(axis=1)

    df["SD Absorbance"] = df[
        [
            "Absorbance 1",
            "Absorbance 2",
            "Absorbance 3"
        ]
    ].std(axis=1, ddof=1)

    df["Corrected Absorbance"] = (
        df["Mean Absorbance"]
        - df["Sample Blank"]
    )

    df["Inhibition (%)"] = (
        (kontrol - df["Corrected Absorbance"])
        / kontrol
    ) * 100

    df["SD Inhibition (%)"] = df["SD Absorbance"] / kontrol * 100

    x = df["Concentration (ppm)"].to_numpy()
    y = df["Inhibition (%)"].to_numpy()

    if len(np.unique(x)) < 3:
        st.warning(
            tr('Enter at least three distinct concentrations.', 'Masukkan minimal tiga konsentrasi berbeda.')
        )
        st.stop()

    m, b = np.polyfit(x, y, 1)

    predicted = m*x+b

    ss_res = np.sum((y-predicted)**2)
    ss_tot = np.sum((y-y.mean())**2)

    r2 = (
        1-ss_res/ss_tot
        if ss_tot > 0
        else np.nan
    )

    ic50 = (50-b)/m if m > 0 else np.nan

    valid = (
        np.isfinite(ic50)
        and m > 0
        and min(y) <= 50 <= max(y)
        and min(x) <= ic50 <= max(x)
        and min(y) >= 0
        and max(y) <= 100
    )

    with tab2:
        st.caption(tr("Default inputs are simulation examples; replace with actual data before reporting.", "Input bawaan merupakan contoh simulasi; ganti dengan data asli sebelum pelaporan."))

        st.subheader(tr('Research Analytics', 'Analisis Penelitian'))

        a, c, d, e = st.columns(4)

        a.metric(
            "IC50",
            f"{ic50:.2f} ppm" if valid else "N/A"
        )

        c.metric("R²", f"{r2:.4f}")

        d.metric(
            tr('Max. Inhibition', 'Inhibisi Maksimum'),
            f"{max(y):.2f}%"
        )

        e.metric(
            tr('Concentrations', 'Jumlah Konsentrasi'),
            len(np.unique(x))
        )

        if not valid:
            st.warning(
                tr('IC50 is not reportable from the current linear model. Check the concentration range, absorbance and 50% response.', 'IC50 belum layak dilaporkan. Periksa rentang konsentrasi, absorbansi, dan respons 50%.')
            )

        if np.isfinite(r2) and r2 < 0.95:
            st.warning(
                tr('Review model linearity. A high R² alone does not establish model validity.', 'Evaluasi linearitas model. R² tinggi saja tidak menjamin model valid.')
            )

        st.subheader(tr('Dose–Response Curve', 'Kurva Dosis–Respons'))

        xx = np.linspace(min(x), max(x), 200)

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=x,
            y=y,
            mode="markers",
            error_y=dict(type="data", array=df["SD Inhibition (%)"].to_numpy(), visible=True),
            name=tr('Experimental Data', 'Data Percobaan'),
            marker=dict(
                size=12,
                color="#5EEAD4"
            )
        ))

        fig.add_trace(go.Scatter(
            x=xx,
            y=m*xx+b,
            mode="lines",
            name=tr('Linear Regression', 'Regresi Linear'),
            line=dict(
                color="#38BDF8",
                width=3
            )
        ))

        fig.add_hline(
            y=50,
            line_dash="dash",
            line_color="#FBBF24",
            annotation_text=tr('50% Inhibition', 'Inhibisi 50%')
        )

        if valid:
            fig.add_vline(
                x=ic50,
                line_dash="dash",
                line_color="#F472B6",
                annotation_text=f"IC50: {ic50:.2f}"
            )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#132033",
            plot_bgcolor="#132033",
            xaxis_title=tr('Concentration (ppm)', 'Konsentrasi (ppm)'),
            yaxis_title=tr('Inhibition (%)', 'Inhibisi (%)'),
            height=500,
            hovermode="closest"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader(tr('Regression Equation', 'Persamaan Regresi'))

        st.latex(
            rf"y={m:.4f}x{b:+.4f}"
        )

        st.latex(
            r"IC_{50}=\frac{50-b}{m}"
        )

        st.subheader(tr('Processed Data', 'Data Hasil Pengolahan'))

        st.dataframe(
            df.round(4),
            column_config=labels(df),
            use_container_width=True
        )

    with tab3:

        st.subheader(tr('Download Research Report', 'Unduh Laporan Penelitian'))

        summary = pd.DataFrame({
            "Parameter": [
                "Researcher",
                "Sample",
                "Solvent",
                "Slope",
                "Intercept",
                "R squared",
                "IC50 (ppm)",
                "Date"
            ],
            "Value": [
                peneliti,
                sampel,
                pelarut,
                m,
                b,
                r2,
                ic50 if valid else "Not reportable",
                datetime.now().strftime("%Y-%m-%d")
            ]
        })

        st.dataframe(
            summary.astype(str),
            use_container_width=True
        )

        output = BytesIO()

        with pd.ExcelWriter(
            output,
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name="DPPH Data",
                index=False
            )

            summary.to_excel(
                writer,
                sheet_name="Research Summary",
                index=False
            )

        st.download_button(
            tr('📥 Download Excel Research Report', '📥 Unduh Laporan Excel'),
            output.getvalue(),
            file_name="ANTIOX_DPPH_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        st.download_button(
            tr('📥 Download CSV Data', '📥 Unduh Data CSV'),
            df.to_csv(index=False).encode("utf-8-sig"),
            file_name="ANTIOX_DPPH_Data.csv",
            mime="text/csv"
        )

# ==========================================
# FRAP ANALYSIS
# ==========================================

elif menu == "🔬 FRAP Analysis":

    st.markdown(clean_html(tr('\n    <div class="hero">\n    <span class="tag">METHOD 02 / FRAP</span>\n    <h1>FRAP Antioxidant Analysis</h1>\n    <p>Ferric Reducing Antioxidant Power</p>\n    </div>\n    ', '\n    <div class="hero">\n    <span class="tag">METODE 02 / FRAP</span>\n    <h1>Analisis Antioksidan FRAP</h1>\n    <p>Daya Reduksi Besi oleh Antioksidan</p>\n    </div>\n    ')), unsafe_allow_html=True)

    st.subheader(tr('Standard Calibration Curve', 'Kurva Kalibrasi Standar'))

    standar = st.selectbox(
        tr('Reference standard', 'Standar pembanding'),
        ["FeSO4", "Trolox", "Ascorbic Acid"]
    )

    satuan = st.selectbox(
        tr('Concentration unit', 'Satuan konsentrasi'),
        ["µmol/L", "mg/L", "mmol/L"]
    )

    st.caption(
        tr('The following calibration values are simulated examples.', 'Nilai kalibrasi berikut merupakan contoh simulasi.')
    )

    data = pd.DataFrame({
        "Concentration": [
            100., 200., 300., 400., 500.
        ],
        "Absorbance": [
            .15, .30, .45, .60, .75
        ]
    })

    frap = st.data_editor(
        data,
        column_config=labels(data),
        num_rows="dynamic",
        use_container_width=True
    )

    frap = frap.apply(
        pd.to_numeric,
        errors="coerce"
    )

    if (
        frap.isna().any().any()
        or not np.isfinite(frap.to_numpy()).all()
        or (frap < 0).any().any()
    ):
        st.error(tr('Check calibration data.', 'Periksa data kalibrasi.'))
        st.stop()

    x = frap["Concentration"].to_numpy()
    y = frap["Absorbance"].to_numpy()

    if len(np.unique(x)) < 3:
        st.warning(tr('Minimum three standard concentrations.', 'Minimal tiga konsentrasi standar berbeda.'))
        st.stop()

    m, b = np.polyfit(x, y, 1)

    ss_tot = np.sum((y-y.mean())**2)

    r2 = (
        1-np.sum((y-(m*x+b))**2)/ss_tot
        if ss_tot > 0 else np.nan
    )

    st.subheader(tr('Sample Measurement', 'Pengukuran Sampel'))

    c1, c2 = st.columns(2)

    with c1:
        sample_abs = st.number_input(
            tr('Sample absorbance', 'Absorbansi sampel'),
            min_value=0.0,
            value=0.45,
            format="%.4f"
        )

    with c2:
        dilution = st.number_input(
            tr('Dilution factor', 'Faktor pengenceran'),
            min_value=1.0,
            value=1.0
        )

    equivalent = (
        (sample_abs-b)/m
        if m > 0 else np.nan
    )

    valid = (
        np.isfinite(equivalent)
        and min(x) <= equivalent <= max(x)
        and min(y) <= sample_abs <= max(y)
    )

    result = equivalent*dilution

    a, c, d = st.columns(3)

    a.metric(
        tr('Standard Equivalent', 'Ekuivalen Standar'),
        f"{result:.2f}" if valid else "N/A"
    )

    c.metric("R²", f"{r2:.4f}")
    d.metric(tr('Standard', 'Standar'), standar)

    if valid:
        st.success(
            tr("Equivalent concentration: ", "Konsentrasi ekuivalen: ") + 
            f"{result:.2f} {satuan} ({standar})"
        )
    else:
        st.warning(
            tr('Sample is outside the valid calibration range.', 'Sampel berada di luar rentang kalibrasi yang valid.')
        )

    xx = np.linspace(min(x), max(x), 100)

    fig = go.Figure()

    fig.add_scatter(
        x=x,
        y=y,
        mode="markers",
        name=tr('Standard Data', 'Data Standar'),
        marker=dict(
            size=12,
            color="#5EEAD4"
        )
    )

    fig.add_scatter(
        x=xx,
        y=m*xx+b,
        mode="lines",
        name=tr('Calibration Curve', 'Kurva Kalibrasi'),
        line=dict(
            color="#38BDF8",
            width=3
        )
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#132033",
        plot_bgcolor="#132033",
        xaxis_title=tr("Standard concentration", "Konsentrasi standar") + f" ({satuan})",
        yaxis_title=tr('Absorbance', 'Absorbansi'),
        height=450
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.latex(r"C=\frac{A-b}{m}\times DF")

    st.caption(
        tr('The output is an equivalent concentration in the selected standard unit. Conversion to equivalents per gram requires sample mass and extraction volume.', 'Hasil berupa konsentrasi ekuivalen dalam satuan standar terpilih. Konversi ke ekuivalen per gram memerlukan massa sampel dan volume ekstraksi.')
    )

# ==========================================
# METHODOLOGY
# ==========================================

elif menu == "📚 Methodology":

    st.title(tr('📚 Scientific Methodology', '📚 Metodologi Ilmiah'))

    st.header(tr('01. DPPH Method', '01. Metode DPPH'))

    st.write(
        tr('DPPH evaluates the ability of antioxidants to scavenge stable free radicals through changes in absorbance.', 'DPPH mengukur kemampuan antioksidan menangkap radikal bebas stabil melalui perubahan absorbansi.')
    )

    st.latex(
        r"\%I=\frac{A_c-(A_s-A_b)}{A_c}\times100"
    )

    st.markdown(dedent(tr('\n    - Ac: Control absorbance\n    - As: Sample absorbance\n    - Ab: Sample blank absorbance\n    - IC50: Concentration producing 50% inhibition\n    ', '\n    - Ac: Absorbansi kontrol\n    - As: Absorbansi sampel\n    - Ab: Absorbansi blanko sampel\n    - IC50: Konsentrasi yang menghasilkan inhibisi 50%\n    ')))

    st.latex(r"y=mx+b")
    st.latex(r"IC_{50}=\frac{50-b}{m}")

    st.header(tr('02. FRAP Method', '02. Metode FRAP'))

    st.write(
        tr('FRAP evaluates the reducing capacity of antioxidants by measuring the reduction of ferric to ferrous ions.', 'FRAP mengukur kemampuan reduksi antioksidan melalui perubahan ion besi(III) menjadi besi(II).')
    )

    st.latex(
        r"Fe^{3+}+e^-\rightarrow Fe^{2+}"
    )

    st.latex(
        r"C=\frac{A-b}{m}\times DF"
    )

    st.header(tr('03. Scientific References', '03. Referensi Ilmiah'))

    st.markdown(dedent("""
    **DPPH**

    Brand-Williams, W., Cuvelier, M. E.,
    & Berset, C. (1995).
    Use of a free radical method to evaluate
    antioxidant activity.
    *LWT - Food Science and Technology, 28*(1), 25–30.

    **FRAP**

    Benzie, I. F. F., & Strain, J. J. (1996).
    The ferric reducing ability of plasma (FRAP)
    as a measure of antioxidant power:
    The FRAP assay.
    *Analytical Biochemistry, 239*(1), 70–76.
    """))

    st.warning(
        tr('Research results require experimental validation and appropriate model selection.', 'Hasil penelitian memerlukan validasi eksperimental dan pemilihan model yang sesuai.')
    )

# ==========================================
# ABOUT PROJECT
# ==========================================

elif menu == "👩‍🔬 About Project":

    st.markdown(clean_html(tr('\n    <div class="hero">\n    <span class="tag">RESEARCH & INNOVATION</span>\n    <h1>About ANTIOX LAB</h1>\n    <p>Bridging Chemistry and Digital Technology.</p>\n    </div>\n    ', '\n    <div class="hero">\n    <span class="tag">PENELITIAN & INOVASI</span>\n    <h1>Tentang ANTIOX LAB</h1>\n    <p>Menghubungkan Kimia dan Teknologi Digital.</p>\n    </div>\n    ')), unsafe_allow_html=True)

    st.subheader(tr('Project Developer', 'Pengembang Proyek'))

    st.markdown(dedent(tr('\n    **Safira Research Project 2026**\n\n    Praktik Logika dan Pemrograman Komputer\n\n    Chemistry and Natural Products Research\n\n    **Technology Stack**\n\n    Python • Streamlit • NumPy • Pandas • Plotly\n\n    **Project Objective**\n\n    Developing a digital platform to simplify\n    antioxidant research calculations, visualization,\n    and scientific data processing.\n    ', '\n    **Safira Research Project 2026**\n\n    Praktik Logika dan Pemrograman Komputer\n\n    Penelitian Kimia dan Bahan Alam\n\n    **Teknologi yang Digunakan**\n\n    Python • Streamlit • NumPy • Pandas • Plotly\n\n    **Tujuan Proyek**\n\n    Mengembangkan platform digital untuk memudahkan perhitungan, visualisasi, dan pengolahan data penelitian antioksidan.\n    ')))

# ==========================================
# FOOTER
# ==========================================

st.markdown(clean_html(tr('\n<div class="footer">\n    <strong>ANTIOX LAB</strong><br>\n    Advanced Antioxidant Research Platform<br><br>\n    © 2026 Safira Research Project\n    | Scientific Computing | Version 3.1\n</div>\n', '\n<div class="footer">\n    <strong>ANTIOX LAB</strong><br>\n    Platform Penelitian Antioksidan<br><br>\n    © 2026 Safira Research Project\n    | Scientific Computing | Version 3.1\n</div>\n')), unsafe_allow_html=True)
