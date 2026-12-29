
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

MODEL_NAME = "gemini-3.5-flash-lite"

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
# AI SCRIPT GENERATOR
# ==========================================

st.subheader("🎬 AI Script Generator")

st.write(
    "Pilih ide konten dan biarkan AI membuat "
    "naskah video lengkap untuk TikTok dan YouTube Shorts."
)

research_result = st.session_state.get("research_result", "")

topic = st.text_input(
    "Judul atau topik video",
    placeholder="Contoh: 5 fakta psikologi manusia yang mengejutkan"
)

if st.button(
    "✨ GENERATE VIDEO SCRIPT",
    type="primary",
    use_container_width=True
):

    if not topic.strip():
        st.warning("Masukkan judul atau topik video terlebih dahulu.")

    elif not platforms:
        st.warning("Pilih minimal satu platform publikasi.")

    else:
        try:
            with st.spinner("AI sedang menulis naskah video..."):

                prompt = f"""
Kamu adalah penulis naskah video pendek profesional.

Buat satu naskah video orisinal berdasarkan informasi berikut.

TOPIK:
{topic}

BAHASA:
{language}

DURASI:
{video_duration}

PLATFORM:
{", ".join(platforms)}

TARGET PRODUKSI:
{daily_target} video per hari.

HASIL RISET NICHE SEBELUMNYA:
{research_result[:10000] if research_result else "Belum tersedia."}

Buat hasil dengan struktur berikut:

1. JUDUL VIDEO
Buat judul menarik dan relevan.

2. HOOK 3 DETIK PERTAMA
Kalimat pembuka yang membuat penonton ingin lanjut menonton.

3. NASKAH NARASI
Buat narasi lengkap sesuai durasi yang dipilih.
Gunakan bahasa alami, menarik, dan mudah dipahami.
Jangan terlalu bertele-tele.

4. STORYBOARD / ARAHAN VISUAL
Bagi video menjadi beberapa adegan.
Untuk setiap adegan tuliskan:
- Perkiraan durasi
- Visual yang harus ditampilkan
- Narasi yang dibacakan
- Teks yang tampil di layar

5. SUBTITLE
Susun subtitle sesuai urutan narasi.
Buat kalimat pendek dan mudah dibaca.

6. AUDIO
Berikan rekomendasi karakter suara narator,
musik latar, dan efek suara.

7. CAPTION DAN DESKRIPSI
Buat caption yang cocok untuk platform pilihan.

8. HASHTAG
Berikan hashtag relevan, jangan menggunakan
hashtag yang tidak berhubungan dengan topik.

9. CALL TO ACTION
Ajak penonton berkomentar, menyukai,
atau mengikuti akun.

10. SARAN THUMBNAIL
Berikan konsep visual thumbnail dan teks singkat.

PENTING:
- Jangan menyalin karya orang lain.
- Jangan membuat klaim fakta palsu.
- Jangan menjanjikan konten pasti viral.
- Pastikan narasi sesuai durasi.
- Buat hasil siap digunakan untuk produksi video.
"""

                script_result = run_gemini(prompt)

                st.session_state["script_result"] = script_result
                st.session_state["script_topic"] = topic

        except Exception as e:
            st.error("Pembuatan naskah gagal.")
            st.code(str(e))


if st.session_state.get("script_result"):

    st.success("NASKAH VIDEO BERHASIL DIBUAT!")

    st.markdown(
        st.session_state["script_result"]
    )

    st.download_button(
        "📥 DOWNLOAD NASKAH VIDEO",
        data=st.session_state["script_result"],
        file_name="naskah_video.txt",
        mime="text/plain",
        use_container_width=True
    )
    
# ==========================================
# AUTOMATIC CONTENT ENGINE
# ==========================================

st.divider()
st.subheader("🤖 AUTOMATIC CONTENT ENGINE")

st.write(
    "Buat topik, naskah, dan audio narasi "
    "secara otomatis dengan satu tombol."
)

if st.button(
    "🚀 GENERATE CONTENT OTOMATIS",
    type="primary",
    use_container_width=True
):

    try:
        import re
        import io
        from gtts import gTTS

        with st.spinner(
            "AI sedang memilih topik dan membuat naskah..."
        ):

            selected_niche = (
                manual_niche
                if niche_mode == "Pilih manual" and manual_niche.strip()
                else "Pilih niche terbaik berdasarkan peluang konten"
            )

            prompt = f"""
Kamu adalah AI Content Director profesional.

Pilih satu topik konten menarik untuk niche:
{selected_niche}

Bahasa: {language}
Platform: {", ".join(platforms)}
Durasi: {video_duration}

Buat konten orisinal yang menarik dan informatif.

Gunakan format berikut:

JUDUL:
Judul video.

HOOK:
Kalimat pembuka yang kuat.

NARASI:
Narasi lengkap untuk dibacakan.
Gunakan bahasa alami dan sesuai durasi.

AKHIR_NARASI

CAPTION:
Caption untuk media sosial.

HASHTAG:
Hashtag yang relevan.

KATA_KUNCI_VISUAL:
Buat 3 sampai 5 kata kunci pencarian gambar
dalam bahasa Inggris yang relevan dengan topik.

VISUAL:
Jelaskan adegan visual yang cocok untuk video.

Jangan mengarang fakta atau statistik.
"""

            result = run_gemini(prompt)

        match = re.search(
            r"NARASI:\s*(.*?)\s*AKHIR_NARASI",
            result,
            re.IGNORECASE | re.DOTALL
        )

        if not match:
            st.error(
                "AI belum menghasilkan format narasi yang sesuai."
            )
        else:
            narration = match.group(1).strip()

            with st.spinner("Membuat audio narasi otomatis..."):

                lang_code = (
                    "id" if language == "Indonesia" else "en"
                )

                tts = gTTS(
                    text=narration,
                    lang=lang_code
                )

                audio_buffer = io.BytesIO()
                tts.write_to_fp(audio_buffer)

                st.session_state["auto_content"] = result
                st.session_state["auto_narration"] = narration
                st.session_state["auto_audio"] = (
                    audio_buffer.getvalue()
                )

            st.success("Produksi tahap pertama berhasil!")

    except Exception as e:
        st.error("Produksi otomatis belum berhasil.")
        st.code(str(e))


if st.session_state.get("auto_content"):

    st.markdown("### 📝 Hasil Konten Otomatis")

    st.markdown(st.session_state["auto_content"])

    st.markdown("### 🎙️ Audio Narasi")

    st.audio(
        st.session_state["auto_audio"],
        format="audio/mp3"
    )

    st.download_button(
        "⬇️ DOWNLOAD AUDIO",
        data=st.session_state["auto_audio"],
        file_name="narasi_otomatis.mp3",
        mime="audio/mpeg"
    )

st.divider()

# ==========================================
# AUTOMATIC VISUAL SEARCH ENGINE
# ==========================================

if st.session_state.get("auto_content"):

    current_content = st.session_state["auto_content"]

    if st.session_state.get("auto_visual_source") != current_content:

        import re
        import requests

        st.subheader("🖼️ Automatic Visual Generator")

        try:
            visual_match = re.search(
                r"KATA_KUNCI_VISUAL\s*:\s*(.*?)(?=\n[A-Z][A-Z_ ]{2,}\s*:|\Z)",
                current_content,
                re.IGNORECASE | re.DOTALL
            )

            if visual_match:
                visual_query = visual_match.group(1).strip()
            else:
                title_match = re.search(
                    r"JUDUL\s*:\s*(.*?)(?=\n[A-Z][A-Z_ ]{2,}\s*:|\Z)",
                    current_content,
                    re.IGNORECASE | re.DOTALL
                )
                visual_query = (
                    title_match.group(1).strip()
                    if title_match
                    else "documentary storytelling"
                )

            visual_query = re.sub(
                r"\s+", " ", visual_query
            )[:180]

            with st.spinner("Mencari gambar yang sesuai..."):

                api_url = "https://commons.wikimedia.org/w/api.php"

                params = {
                    "action": "query",
                    "generator": "search",
                    "gsrsearch": "filetype:bitmap " + visual_query,
                    "gsrnamespace": 6,
                    "gsrlimit": 10,
                    "prop": "imageinfo",
                    "iiprop": "url|extmetadata",
                    "iiurlwidth": 1280,
                    "format": "json"
                }

                headers = {
                    "User-Agent": "AIContentCreator/1.0 (Streamlit app)"
                }

                response = requests.get(
                    api_url,
                    params=params,
                    headers=headers,
                    timeout=25
                )

                response.raise_for_status()

                data = response.json()
                pages = data.get("query", {}).get("pages", {})

                selected_image = None

                for page in sorted(
                    pages.values(),
                    key=lambda x: x.get("index", 999)
                ):
                    image_info = page.get("imageinfo", [])

                    if image_info:
                        info = image_info[0]

                        image_url = info.get("thumburl") or info.get("url")

                        if image_url:
                            selected_image = {
                                "url": image_url,
                                "source": info.get("descriptionurl", ""),
                                "metadata": info.get("extmetadata", {})
                            }
                            break

                if selected_image:

                    image_response = requests.get(
                        selected_image["url"],
                        headers=headers,
                        timeout=30
                    )

                    image_response.raise_for_status()

                    st.session_state["auto_image"] = (
                        image_response.content
                    )

                    st.session_state["auto_image_source"] = current_content

                    metadata = selected_image["metadata"]

                    artist = metadata.get("Artist", {}).get(
                        "value", "Tidak dicantumkan"
                    )

                    license_name = metadata.get(
                        "LicenseShortName", {}
                    ).get("value", "Periksa lisensi sumber")

                    st.session_state["auto_image_artist"] = artist
                    st.session_state["auto_image_license"] = license_name
                    st.session_state["auto_image_url"] = selected_image["source"]

                    st.success("Visual berhasil ditemukan!")

                else:
                    st.session_state["auto_image_source"] = current_content
                    st.warning(
                        "Belum ditemukan gambar yang cocok. "
                        "Coba hasilkan konten dengan topik lain."
                    )

        except Exception as e:
            st.error("Pencarian visual gagal.")
            st.code(str(e))

    if st.session_state.get("auto_image_source") == current_content:

        if st.session_state.get("auto_image"):

            st.markdown("### Hasil Visual Otomatis")

            st.image(
                st.session_state["auto_image"],
                use_container_width=True
            )

            st.caption(
                "Pembuat: " +
                st.session_state.get(
                    "auto_image_artist", "Tidak dicantumkan"
                )
            )

            st.caption(
                "Lisensi: " +
                st.session_state.get(
                    "auto_image_license", "Periksa lisensi sumber"
                )
            )

            image_source_url = st.session_state.get(
                "auto_image_url", ""
            )

            if image_source_url:
                st.markdown(
                    f"[Lihat sumber dan ketentuan penggunaan gambar]({image_source_url})"
                )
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
# ==========================================
# VIDEO PRODUCTION ENGINE
# ==========================================

st.divider()
st.subheader("🎬 Video Production Engine")

st.write("Buat video MP4 dari gambar dan audio narasi.")

uploaded_image = st.file_uploader(
    "Upload gambar atau visual video",
    type=["jpg", "jpeg", "png"]
)

uploaded_audio = st.file_uploader(
    "Upload audio narasi MP3",
    type=["mp3"]
)

video_duration = st.slider(
    "Durasi video (detik)",
    min_value=10,
    max_value=60,
    value=30
)

if st.button("🎬 BUAT VIDEO MP4", type="primary"):

    if uploaded_image is None or uploaded_audio is None:
        st.warning("Upload gambar dan audio terlebih dahulu.")

    else:
        try:
            import tempfile
            import os
            from moviepy import ImageClip, AudioFileClip

            with tempfile.TemporaryDirectory() as temp_dir:

                image_path = os.path.join(temp_dir, "visual.png")
                audio_path = os.path.join(temp_dir, "narasi.mp3")
                video_path = os.path.join(temp_dir, "hasil_video.mp4")

                with open(image_path, "wb") as f:
                    f.write(uploaded_image.getvalue())

                with open(audio_path, "wb") as f:
                    f.write(uploaded_audio.getvalue())

                audio_clip = AudioFileClip(audio_path)

                duration = min(
                    video_duration,
                    audio_clip.duration
                )

                image_clip = (
                    ImageClip(image_path)
                    .with_duration(duration)
                    .with_audio(audio_clip.subclipped(0, duration))
                )

                image_clip.write_videofile(
                    video_path,
                    fps=24,
                    codec="libx264",
                    audio_codec="aac",
                    logger=None
                )

                with open(video_path, "rb") as f:
                    video_bytes = f.read()

                st.video(video_bytes)

                st.download_button(
                    "⬇️ DOWNLOAD VIDEO MP4",
                    data=video_bytes,
                    file_name="video_ai.mp4",
                    mime="video/mp4"
                )

                audio_clip.close()
                image_clip.close()

                st.success("Video MP4 berhasil dibuat!")

        except Exception as e:
            st.error(f"Gagal membuat video: {e}")
# ==========================================
# AI VOICE GENERATOR
# ==========================================

st.divider()
st.subheader("🎙️ AI Voice Generator")

st.write("Ubah naskah menjadi suara otomatis.")

voice_text = st.text_area(
    "Masukkan teks narasi",
    height=180,
    placeholder="Masukkan naskah video di sini..."
)

voice_language = st.selectbox(
    "Bahasa suara",
    ["Indonesia", "English"]
)

slow_voice = st.checkbox("Gunakan suara lebih lambat")

if st.button("GENERATE SUARA", type="primary"):

    if not voice_text.strip():
        st.warning("Masukkan teks narasi terlebih dahulu.")

    else:
        try:
            from gtts import gTTS
            import io

            lang_code = "id" if voice_language == "Indonesia" else "en"

            tts = gTTS(
                text=voice_text,
                lang=lang_code,
                slow=slow_voice
            )

            audio_buffer = io.BytesIO()
            tts.write_to_fp(audio_buffer)

            audio_data = audio_buffer.getvalue()

            st.audio(audio_data, format="audio/mp3")

            st.download_button(
                "⬇️ DOWNLOAD AUDIO MP3",
                data=audio_data,
                file_name="narasi_ai.mp3",
                mime="audio/mpeg"
            )

            st.success("Suara berhasil dibuat!")

        except Exception as e:
            st.error(f"Gagal membuat suara: {e}")
