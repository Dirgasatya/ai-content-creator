
import streamlit as st
from datetime import datetime
from google import genai

# ==========================================
# KONFIGURASI
# ==========================================

st.set_page_config(
    page_title="AI Content Creator",
    page_icon="🧠",
    layout="wide"
)

MODEL_NAME = "gemini-3.5-flash"

# ==========================================
# KONEKSI GEMINI
# ==========================================

def get_gemini_client():
    api_key = st.secrets["GOOGLE_API_KEY"]
    return genai.Client(api_key=api_key)


def run_gemini(prompt):
    client = get_gemini_client()

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text


# ==========================================
# HEADER
# ==========================================

st.title("🧠 AI CONTENT CREATOR")
st.caption("Autonomous Content Research, Production & Publishing")

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("⚙️ Pengaturan")

niche_mode = st.sidebar.selectbox(
    "Mode pemilihan niche",
    ["AI memilih sendiri", "Pilih manual"]
)

manual_niche = ""

if niche_mode == "Pilih manual":
    manual_niche = st.sidebar.text_input(
        "Masukkan niche",
        placeholder="Contoh: fakta psikologi"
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
st.sidebar.info("AI Content Creator v2.0")

# ==========================================
# DASHBOARD
# ==========================================

st.subheader("📊 Dashboard Utama")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Video", "0")
col2.metric("Total Views", "0")
col3.metric("Niche Aktif", "0")
col4.metric("Antrean Video", "0")

st.divider()

# ==========================================
# STATUS SISTEM
# ==========================================

st.subheader("🖥️ Status Sistem")

research_status = (
    "Riset selesai"
    if st.session_state.get("research_result")
    else "Menunggu riset"
)

systems = [
    ("AI Research Engine", research_status),
    ("AI Script Generator", "Menunggu aktivasi"),
    ("AI Voice Generator", "Menunggu aktivasi"),
    ("Video Production Engine", "Menunggu aktivasi"),
    ("YouTube Publisher", "Menunggu integrasi resmi"),
    ("TikTok Publisher", "Menunggu integrasi resmi"),
    ("AI Analytics", "Menunggu integrasi")
]

for name, status in systems:
    st.write(f"⚪ **{name}** — {status}")

st.divider()

# ==========================================
# AI NICHE RESEARCH ENGINE
# ==========================================

st.subheader("🔎 AI Niche Research")

st.write(
    "AI akan menganalisis peluang niche dan "
    "menghasilkan ide konten untuk platform pilihanmu."
)

if st.button(
    "🚀 MULAI RISET NICHE",
    type="primary",
    use_container_width=True
):

    if not platforms:
        st.warning("Pilih minimal satu platform publikasi.")

    elif niche_mode == "Pilih manual" and not manual_niche.strip():
        st.warning("Masukkan niche yang ingin dianalisis.")

    else:
        try:
            with st.spinner(
                "Gemini sedang menganalisis peluang konten..."
            ):

                niche_instruction = (
                    "Pilih sendiri satu niche terbaik "
                    "yang memiliki peluang pengembangan jangka panjang."
                    if niche_mode == "AI memilih sendiri"
                    else f"Analisis niche berikut: {manual_niche}"
                )

                prompt = f"""
Kamu adalah AI Content Research Strategist profesional.

TUGAS:
{niche_instruction}

TARGET:
- Bahasa konten: {language}
- Platform: {", ".join(platforms)}
- Target produksi: {daily_target} video per hari
- Durasi: {video_duration}

Buat laporan riset yang terstruktur dengan:

1. REKOMENDASI NICHE
Pilih niche dan jelaskan alasannya.

2. TARGET AUDIENS
Jelaskan usia, minat, kebutuhan, dan masalah audiens.

3. ANALISIS PELUANG
Jelaskan peluang konten, persaingan, dan potensi
pengembangan jangka panjang.

4. SEPULUH IDE KONTEN
Untuk setiap ide berikan:
- Judul menarik
- Hook pembuka
- Ringkasan isi
- Alasan ide menarik bagi penonton
- Skor potensi viral 1 sampai 100

5. STRATEGI PRODUKSI
Berikan rekomendasi jadwal dan format konten.

6. REKOMENDASI UTAMA
Pilih tiga ide terbaik untuk diproduksi terlebih dahulu.

PENTING:
- Buat ide orisinal.
- Hindari klaim fakta yang tidak dapat dipastikan.
- Jangan mengarang data jumlah pencarian, views,
  atau tren real-time.
- Skor viral adalah estimasi AI, bukan jaminan.
- Bedakan analisis berdasarkan pola umum dengan
  data tren aktual.
- Gunakan bahasa yang mudah dipahami.
"""

                result = run_gemini(prompt)

                st.session_state["research_result"] = result
                st.session_state["research_time"] = (
                    datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                )

        except Exception as e:
            st.error("Riset belum berhasil dijalankan.")
            st.code(str(e))

if st.session_state.get("research_result"):

    st.success("AI NICHE RESEARCH BERHASIL!")

    st.caption(
        "Waktu riset: " +
        st.session_state.get("research_time", "-")
    )

    st.markdown(st.session_state["research_result"])

    st.download_button(
        "📥 DOWNLOAD HASIL RISET",
        data=st.session_state["research_result"],
        file_name="hasil_riset_niche.txt",
        mime="text/plain",
        use_container_width=True
    )

st.divider()

# ==========================================
# CONTENT GENERATOR
# ==========================================

st.subheader("🎬 AI Content Generator")

topic = st.text_input(
    "Topik konten",
    placeholder="Kosongkan untuk menggunakan ide otomatis"
)

if st.button("BUAT IDE KONTEN", use_container_width=True):
    st.info(
        "AI Script Generator akan diaktifkan "
        "setelah AI Research Engine berhasil diuji."
    )

st.divider()

# ==========================================
# PUBLISHING CENTER
# ==========================================

st.subheader("📤 Publishing Center")

for platform in platforms:
    st.write(f"📌 {platform}: Menunggu integrasi resmi")

st.divider()

# ==========================================
# AKTIVITAS
# ==========================================

st.subheader("📋 Aktivitas Sistem")

st.caption(
    "Waktu dashboard: " +
    datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)

st.success("Dashboard berhasil dimuat.")
