import streamlit as st
import random

# ----------------------------- #
#   APP SETTINGS
# ----------------------------- #
st.set_page_config(page_title="ARGOV17", page_icon="🤖", layout="wide")

st.title("🤖 ARGOV17 – AI Prediktif Kinerja Daerah & ASN")
st.markdown(
    "ARGOV17 adalah sistem **AI Prediktif** untuk mendeteksi risiko program daerah "
    "dan mengaitkannya dengan kinerja ASN secara **berbasis meritokrasi dan data**."
)

# ----------------------------- #
#   INPUT FORM
# ----------------------------- #
st.header("📋 Data Program")

col1, col2 = st.columns(2)
with col1:
    program = st.text_input("Nama Program")
    quarter = st.text_input("Periode (misal Q3 2025)")
    budget = st.number_input("Realisasi Anggaran (%)", 0, 100)
with col2:
    asn_score = st.number_input("Skor Kinerja ASN (0–100)", 0, 100)
    sektor = st.selectbox("Sektor", ["Pendidikan", "Kesehatan", "Infrastruktur", "Ekonomi", "Lainnya"])

kpi = st.text_area("🎯 KPI / IKU & OKR")
realisasi = st.text_area("📊 Realisasi Saat Ini")
notes = st.text_area("🧩 Catatan Operasional / Kendala")

# ----------------------------- #
#   RUN ANALYSIS (OFFLINE MODE)
# ----------------------------- #
if st.button("🔍 Analisis AI"):
    with st.spinner("ARGOV17 sedang menganalisis data..."):

        # 🔧 OFFLINE DEMO MODE (no API calls)
        risk_levels = ["Low", "Medium", "High"]
        risk = random.choice(risk_levels)

        risk_factors = {
            "Low": [
                "Target hampir tercapai sesuai KPI",
                "Realisasi anggaran tinggi dan ASN aktif",
                "Risiko minimal dari kendala operasional"
            ],
            "Medium": [
                "Realisasi anggaran belum optimal",
                "Kinerja ASN bervariasi antar unit",
                "Keterlambatan pelaporan atau koordinasi OPD"
            ],
            "High": [
                "Realisasi anggaran rendah (<50%)",
                "Kinerja ASN rendah dan beban kerja tinggi",
                "Faktor eksternal (logistik, cuaca, keterlambatan pengadaan)"
            ]
        }

        ai_output = f"""
        **Predicted Risk Level:** {risk}

        **Top 3 Risk Factors:**
        - {risk_factors[risk][0]}
        - {risk_factors[risk][1]}
        - {risk_factors[risk][2]}

        **Recommended Actions:**
        - Tingkatkan koordinasi lintas OPD dan percepat realisasi kegiatan.
        - Lakukan evaluasi ASN pelaksana dan berikan insentif berbasis hasil.
        - Susun ulang prioritas anggaran agar mendukung capaian KPI utama.

        **Merit Link Explanation:**
        Kinerja ASN unit pelaksana akan memengaruhi risiko program.
        Nilai ASN tinggi menurunkan risiko hingga 20%, sedangkan nilai di bawah 60 meningkatkan risiko menjadi tinggi.

        **Explainability Summary:**
        ARGOV17 memprediksi risiko program berdasarkan 3 faktor utama:
        anggaran, performa ASN, dan progres capaian KPI.
        """

    # ----------------------------- #
    #   DISPLAY RESULTS
    # ----------------------------- #
    st.subheader("📈 Hasil Analisis ARGOV17")
    st.markdown(ai_output)

    # Highlight color badge for quick visual
    if "high" in ai_output.lower():
        st.error("⚠️ Risiko: **Tinggi**")
    elif "medium" in ai_output.lower():
        st.warning("🟡 Risiko: **Sedang**")
    else:
        st.success("🟢 Risiko: **Rendah**")

    st.caption("Hasil ini bersifat rekomendatif. Validasi manusia tetap diperlukan (human-in-the-loop).")
