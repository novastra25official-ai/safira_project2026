import streamlit as st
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

st.markdown("""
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
    padding: 55px 40px;
    border-radius: 25px;
    background: linear-gradient(
        120deg, #102A43, #115E59, #102235
    );
    border: 1px solid #287A73;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 48px;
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
    min-height: 210px;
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
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("""
<h1 style="color:#5EEAD4;font-size:32px;">
🧬 ANTIOX LAB
</h1>
<p style="color:#94A3B8;">
Scientific Research Platform
</p>
""", unsafe_allow_html=True)

st.sidebar.divider()
bahasa = st.sidebar.selectbox(
    "🌐 Language / Bahasa",
    ["English", "Bahasa Indonesia"]
)

indo = bahasa == "Bahasa Indonesia"

st.sidebar.divider()


terjemahan = {
    "🏠 Home": "🏠 Beranda",
    "🧪 DPPH Analysis": "🧪 Analisis DPPH",
    "🔬 FRAP Analysis": "🔬 Analisis FRAP",
    "📚 Methodology": "📚 Metodologi",
    "👩‍🔬 About Project": "👩‍🔬 Tentang Project"
}

menu = st.sidebar.radio(
    "RUANG PENELITIAN" if indo else "RESEARCH WORKSPACE",
    list(terjemahan.keys()),
    format_func=lambda x: terjemahan[x] if indo else x
)


st.sidebar.divider()

st.sidebar.caption("SYSTEM STATUS")
st.sidebar.success("● Platform Online")
st.sidebar.caption("VERSION 2.0")
st.sidebar.caption("Safira Research Project 2026")

# ==========================================
# HOME PAGE
# ==========================================

if menu == "🏠 Home":

        st.markdown(f"""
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
        {"Data Akurat • Analisis Cerdas • Penelitian Ilmiah" if indo else "Precision Data • Smart Analysis • Scientific Research"}
        </p>
    </div>
    """, unsafe_allow_html=True)


       a.metric("Metode Analisis" if indo else "Analytical Methods", "02")
    b.metric("Alat Penelitian" if indo else "Research Tools", "05")
    c.metric("Versi Platform" if indo else "Platform Version", "2.0")


    st.subheader("Explore Research Tools")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
        <h3>🧪 DPPH Analysis</h3>
        <p>Calculate radical scavenging activity,
        percentage inhibition, regression,
        and IC50 values.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
        <h3>🔬 FRAP Analysis</h3>
        <p>Evaluate ferric reducing antioxidant
        power using standard calibration
        and absorbance measurements.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
        <h3>📊 Research Reports</h3>
        <p>Generate interactive graphs,
        statistical calculations, and
        downloadable research data.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "Select an analytical method from the "
        "navigation menu to begin your research."
    )

# ==========================================
# DPPH ANALYSIS
# ==========================================

elif menu == "🧪 DPPH Analysis":

    st.markdown("""
    <div class="hero">
    <span class="tag">METHOD 01 / DPPH</span>
    <h1>DPPH Antioxidant Analysis</h1>
    <p>Free Radical Scavenging Activity Calculator</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs([
        "01 — Sample Data",
        "02 — Analysis Results",
        "03 — Export Report"
    ])

    with tab1:

        st.subheader("Sample Information")

        c1, c2 = st.columns(2)

        with c1:
            sampel = st.text_input(
                "Sample name",
                "Ekstrak daun iler"
            )

            pelarut = st.selectbox(
                "Extraction solvent",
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
                "Researcher name",
                "Safira"
            )

            kontrol = st.number_input(
                "DPPH control absorbance",
                min_value=0.0001,
                value=0.8000,
                format="%.4f"
            )

        st.subheader("Experimental Data")

        st.caption(
            "Default values are simulated data. "
            "Replace them with actual measurements."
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

        sumber = st.radio(
            "Data source",
            ["Manual Input", "Upload Excel"],
            horizontal=True
        )

        if sumber == "Upload Excel":

            upload = st.file_uploader(
                "Upload research data",
                type=["xlsx", "csv"]
            )

            if upload is not None:
                try:
                    if upload.name.endswith(".csv"):
                        contoh = pd.read_csv(upload)
                    else:
                        contoh = pd.read_excel(upload)
                except Exception:
                    st.error("Unable to read file.")
                    st.stop()

        df = st.data_editor(
            contoh,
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
        st.error("Column names must match the template.")
        st.stop()

    df = df[kolom].apply(
        pd.to_numeric,
        errors="coerce"
    )

    if df.empty or df.isna().any().any():
        st.error("Complete all numerical data.")
        st.stop()

    if not np.isfinite(df.to_numpy()).all():
        st.error("Invalid numerical values.")
        st.stop()

    if (df < 0).any().any():
        st.error("Negative input values are invalid.")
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

    x = df["Concentration (ppm)"].to_numpy()
    y = df["Inhibition (%)"].to_numpy()

    if len(np.unique(x)) < 3:
        st.warning(
            "Enter at least three distinct concentrations."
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

        st.subheader("Research Analytics")

        a, c, d, e = st.columns(4)

        a.metric(
            "IC50",
            f"{ic50:.2f} ppm" if valid else "N/A"
        )

        c.metric("R²", f"{r2:.4f}")

        d.metric(
            "Max. Inhibition",
            f"{max(y):.2f}%"
        )

        e.metric(
            "Concentrations",
            len(np.unique(x))
        )

        if not valid:
            st.warning(
                "IC50 is not reportable from the current "
                "linear model. Check the concentration "
                "range, absorbance and 50% response."
            )

        if np.isfinite(r2) and r2 < 0.95:
            st.warning(
                "Review model linearity. A high R² alone "
                "does not establish model validity."
            )

        st.subheader("Dose–Response Curve")

        xx = np.linspace(min(x), max(x), 200)

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=x,
            y=y,
            mode="markers",
            name="Experimental Data",
            marker=dict(
                size=12,
                color="#5EEAD4"
            )
        ))

        fig.add_trace(go.Scatter(
            x=xx,
            y=m*xx+b,
            mode="lines",
            name="Linear Regression",
            line=dict(
                color="#38BDF8",
                width=3
            )
        ))

        fig.add_hline(
            y=50,
            line_dash="dash",
            line_color="#FBBF24",
            annotation_text="50% Inhibition"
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
            xaxis_title="Concentration (ppm)",
            yaxis_title="Inhibition (%)",
            height=500,
            hovermode="closest"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Regression Equation")

        st.latex(
            rf"y={m:.4f}x{b:+.4f}"
        )

        st.latex(
            r"IC_{50}=\frac{50-b}{m}"
        )

        st.subheader("Processed Data")

        st.dataframe(
            df.round(4),
            use_container_width=True
        )

    with tab3:

        st.subheader("Download Research Report")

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
            summary,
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
            "📥 Download Excel Research Report",
            output.getvalue(),
            file_name="ANTIOX_DPPH_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        st.download_button(
            "📥 Download CSV Data",
            df.to_csv(index=False).encode("utf-8-sig"),
            file_name="ANTIOX_DPPH_Data.csv",
            mime="text/csv"
        )

# ==========================================
# FRAP ANALYSIS
# ==========================================

elif menu == "🔬 FRAP Analysis":

    st.markdown("""
    <div class="hero">
    <span class="tag">METHOD 02 / FRAP</span>
    <h1>FRAP Antioxidant Analysis</h1>
    <p>Ferric Reducing Antioxidant Power</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Standard Calibration Curve")

    standar = st.selectbox(
        "Reference standard",
        ["FeSO4", "Trolox", "Ascorbic Acid"]
    )

    satuan = st.selectbox(
        "Concentration unit",
        ["µmol/L", "mg/L", "mmol/L"]
    )

    st.caption(
        "The following calibration values "
        "are simulated examples."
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
        st.error("Check calibration data.")
        st.stop()

    x = frap["Concentration"].to_numpy()
    y = frap["Absorbance"].to_numpy()

    if len(np.unique(x)) < 3:
        st.warning("Minimum three standard concentrations.")
        st.stop()

    m, b = np.polyfit(x, y, 1)

    ss_tot = np.sum((y-y.mean())**2)

    r2 = (
        1-np.sum((y-(m*x+b))**2)/ss_tot
        if ss_tot > 0 else np.nan
    )

    st.subheader("Sample Measurement")

    c1, c2 = st.columns(2)

    with c1:
        sample_abs = st.number_input(
            "Sample absorbance",
            min_value=0.0,
            value=0.45,
            format="%.4f"
        )

    with c2:
        dilution = st.number_input(
            "Dilution factor",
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
        "Standard Equivalent",
        f"{result:.2f}" if valid else "N/A"
    )

    c.metric("R²", f"{r2:.4f}")
    d.metric("Standard", standar)

    if valid:
        st.success(
            f"Equivalent concentration: "
            f"{result:.2f} {satuan} ({standar})"
        )
    else:
        st.warning(
            "Sample is outside the valid calibration range."
        )

    xx = np.linspace(min(x), max(x), 100)

    fig = go.Figure()

    fig.add_scatter(
        x=x,
        y=y,
        mode="markers",
        name="Standard Data",
        marker=dict(
            size=12,
            color="#5EEAD4"
        )
    )

    fig.add_scatter(
        x=xx,
        y=m*xx+b,
        mode="lines",
        name="Calibration Curve",
        line=dict(
            color="#38BDF8",
            width=3
        )
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#132033",
        plot_bgcolor="#132033",
        xaxis_title=f"Standard concentration ({satuan})",
        yaxis_title="Absorbance",
        height=450
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.latex(r"C=\frac{A-b}{m}\times DF")

    st.caption(
        "The output is an equivalent concentration "
        "in the selected standard unit. Conversion "
        "to equivalents per gram requires sample mass "
        "and extraction volume."
    )

# ==========================================
# METHODOLOGY
# ==========================================

elif menu == "📚 Methodology":

    st.title("📚 Scientific Methodology")

    st.header("01. DPPH Method")

    st.write(
        "DPPH evaluates the ability of antioxidants "
        "to scavenge stable free radicals through "
        "changes in absorbance."
    )

    st.latex(
        r"\%I=\frac{A_c-(A_s-A_b)}{A_c}\times100"
    )

    st.markdown("""
    - Ac: Control absorbance
    - As: Sample absorbance
    - Ab: Sample blank absorbance
    - IC50: Concentration producing 50% inhibition
    """)

    st.latex(r"y=mx+b")
    st.latex(r"IC_{50}=\frac{50-b}{m}")

    st.header("02. FRAP Method")

    st.write(
        "FRAP evaluates the reducing capacity of "
        "antioxidants by measuring the reduction "
        "of ferric to ferrous ions."
    )

    st.latex(
        r"Fe^{3+}+e^-\rightarrow Fe^{2+}"
    )

    st.latex(
        r"C=\frac{A-b}{m}\times DF"
    )

    st.header("03. Scientific References")

    st.markdown("""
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
    """)

    st.warning(
        "Research results require experimental validation "
        "and appropriate model selection."
    )

# ==========================================
# ABOUT PROJECT
# ==========================================

elif menu == "👩‍🔬 About Project":

    st.markdown("""
    <div class="hero">
    <span class="tag">RESEARCH & INNOVATION</span>
    <h1>About ANTIOX LAB</h1>
    <p>Bridging Chemistry and Digital Technology.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Project Developer")

    st.markdown("""
    **Safira Research Project 2026**

    Praktik Logika dan Pemrograman Komputer

    Chemistry and Natural Products Research

    **Technology Stack**

    Python • Streamlit • NumPy • Pandas • Plotly

    **Project Objective**

    Developing a digital platform to simplify
    antioxidant research calculations, visualization,
    and scientific data processing.
    """)

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    <strong>ANTIOX LAB</strong><br>
    Advanced Antioxidant Research Platform<br><br>
    © 2026 Safira Research Project
    | Scientific Computing | Version 2.0
</div>
""", unsafe_allow_html=True)
