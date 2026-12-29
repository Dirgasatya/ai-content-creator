
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="AI Content Creator",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 AI CONTENT CREATOR")
st.caption("Autonomous Content Research, Production & Publishing")

# SIDEBAR
st.sidebar.title("⚙️ Pengaturan")

niche_mode = st.sidebar.selectbox(
    "Mode pemilihan niche",
    ["AI memilih sendiri", "Pilih manual"]
)

language = st.sidebar.selectbox(
    "Bahasa konten",
    ["Indonesia", "English"]
)

daily_target = st.sidebar.selectbox(
    "Target video per hari",
    [1, 2, 3, 5]
)

video_duration = st.sidebar.selectbox(
    "Durasi video",
    ["30 detik", "45 detik", "60 detik"]
)

platforms = st.sidebar.multiselect(
    "Platform publikasi",
    ["YouTube Shorts", "TikTok"],
    default=["YouTube Shorts", "TikTok"]
)

st.sidebar.divider()
st.sidebar.info("AI Content Creator v1.0")

# DASHBOARD
st.subheader("📊 Dashboard Utama")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Video", "0")
col2.metric("Total Views", "0")
col3.metric("Niche Aktif", "0")
col4.metric("Antrean Video", "0")

st.divider()

# STATUS SISTEM
st.subheader("🖥️ Status Sistem")

systems = [
    ("AI Research Engine", "Belum diaktifkan"),
    ("AI Script Generator", "Belum diaktifkan"),
    ("AI Voice Generator", "Belum diaktifkan"),
    ("Video Production Engine", "Belum diaktifkan"),
    ("YouTube Publisher", "Belum terhubung"),
    ("TikTok Publisher", "Belum terhubung"),
    ("AI Analytics", "Belum diaktifkan")
]

for name, status in systems:
    st.write(f"⚪ **{name}** — {status}")

st.divider()

# NICHE RESEARCH
st.subheader("🔎 AI Niche Research")

if st.button("🚀 MULAI RISET NICHE", use_container_width=True):
    st.info(
        "Mesin riset niche akan diaktifkan "
        "setelah integrasi AI selesai."
    )

st.divider()

# CONTENT GENERATOR
st.subheader("🎬 AI Content Generator")

topic = st.text_input(
    "Topik konten (kosongkan untuk ide otomatis)",
    placeholder="Contoh: fakta psikologi manusia"
)

if st.button("BUAT IDE KONTEN", use_container_width=True):
    st.info("AI Content Generator akan dihubungkan pada tahap berikutnya.")

st.divider()

# PUBLISHING
st.subheader("📤 Publishing Center")

for platform in platforms:
    st.write(f"📌 {platform}: Menunggu integrasi resmi")

st.divider()

# ACTIVITY
st.subheader("📋 Aktivitas Sistem")

st.caption(
    "Waktu dashboard: " +
    datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)

st.success("Dashboard berhasil dimuat.")

# ==========================================
# TES KONEKSI GEMINI AI
# ==========================================

st.divider()
st.subheader("🧠 TES KONEKSI GEMINI AI")

if st.button("UJI KONEKSI GEMINI", type="primary", use_container_width=True):
    try:
        from google import genai

        api_key = st.secrets["GOOGLE_API_KEY"]
        client = genai.Client(api_key=api_key)

        with st.spinner("Menghubungkan ke Gemini AI..."):
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents="Jawab singkat: Gemini AI berhasil terhubung!"
            )

        st.success("KONEKSI GEMINI BERHASIL!")
        st.write(response.text)

    except Exception as e:
        st.error("Koneksi belum berhasil.")
        st.code(str(e))
