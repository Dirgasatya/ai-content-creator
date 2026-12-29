
import streamlit as st
import pandas as pd
import requests
import io
import re
from datetime import datetime
from PIL import Image, ImageOps
from gtts import gTTS
from google import genai
from moviepy import ImageClip, AudioFileClip

# ==========================================
# KONFIGURASI APLIKASI
# ==========================================

st.set_page_config(
    page_title="AI Content Creator",
    page_icon="🎬",
    layout="wide"
)

MODEL_NAME = "gemini-3.5-flash-lite"

# ==========================================
# KONEKSI GEMINI
# ==========================================

def get_gemini_client():
    api_key = st.secrets.get("GOOGLE_API_KEY", "")

    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY belum dipasang di Streamlit Secrets."
        )

    return genai.Client(api_key=api_key)


def run_gemini(prompt):
    client = get_gemini_client()

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini tidak menghasilkan teks.")

    return response.text


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🎬 AI CONTENT CREATOR")

mode = st.sidebar.selectbox(
    "Mode Konten",
    ["AI Otomatis", "Manual"]
)

language = st.sidebar.selectbox(
    "Bahasa Konten",
    ["Indonesia", "English"]
)

video_duration = st.sidebar.selectbox(
    "Durasi Video",
    [30, 45, 60]
)

platform = st.sidebar.selectbox(
    "Platform",
    ["TikTok", "YouTube Shorts", "Keduanya"]
)

daily_target = st.sidebar.selectbox(
    "Target Konten Harian",
    [1, 2, 3, 5]
)

# ==========================================
# DASHBOARD
# ==========================================

st.title("🎬 AI CONTENT CREATOR")
st.caption(
    "Platform riset, penulisan naskah, suara, dan produksi video."
)

st.success("Dashboard berhasil dimuat.")

# ==========================================
# AI RESEARCH ENGINE
# ==========================================

st.divider()
st.header("🔎 AI Research Engine")

if "research_result" not in st.session_state:
    st.session_state.research_result = ""

niche = st.text_input(
    "Masukkan niche atau tema konten",
    placeholder="Contoh: kisah misteri, motivasi, sejarah"
)

if st.button("🔍 RISET IDE KONTEN", use_container_width=True):
    if not niche.strip():
        st.warning("Masukkan niche terlebih dahulu.")
    else:
        try:
            with st.spinner("AI sedang melakukan riset..."):
                prompt = f"""
                Buat riset ide konten {niche}.
                Bahasa: {language}.

                Berikan:
                1. Analisis target penonton.
                2. Sepuluh ide konten potensial.
                3. Lima hook pembuka yang menarik.
                4. Rekomendasi judul.
                5. Strategi agar konten menarik di TikTok
                   dan YouTube Shorts.
                """

                result = run_gemini(prompt)
                st.session_state.research_result = result

        except Exception as error:
            st.error("Riset gagal dilakukan.")
            st.code(str(error))

if st.session_state.research_result:
    st.markdown(st.session_state.research_result)


# ==========================================
# AI SCRIPT GENERATOR
# ==========================================

st.divider()
st.header("✍️ AI Script Generator")

if "generated_script" not in st.session_state:
    st.session_state.generated_script = ""

script_topic = st.text_input(
    "Topik video",
    placeholder="Contoh: 5 kebiasaan orang sukses"
)

script_style = st.selectbox(
    "Gaya penyampaian",
    [
        "Storytelling",
        "Motivasi",
        "Fakta mengejutkan",
        "Edukasi",
        "Misteri"
    ]
)

if st.button("🚀 GENERATE SCRIPT", use_container_width=True):
    if not script_topic.strip():
        st.warning("Masukkan topik video terlebih dahulu.")
    else:
        try:
            with st.spinner("AI sedang menulis naskah..."):
                prompt = f"""
                Buat naskah video pendek untuk {platform}.

                Topik: {script_topic}
                Gaya: {script_style}
                Bahasa: {language}
                Durasi target: {video_duration} detik.

                Susunan:
                JUDUL:
                HOOK:
                NARASI:
                CAPTION:
                HASHTAG:

                Buat narasi menarik, alami, dan sesuai durasi.
                Jangan menambahkan klaim fakta yang tidak jelas.
                """

                result = run_gemini(prompt)
                st.session_state.generated_script = result

        except Exception as error:
            st.error("Pembuatan naskah gagal.")
            st.code(str(error))

if st.session_state.generated_script:
    st.markdown(st.session_state.generated_script)

    st.download_button(
        "⬇️ DOWNLOAD SCRIPT TXT",
        data=st.session_state.generated_script,
        file_name="script_konten.txt",
        mime="text/plain"
    )

# ==========================================
# AI VOICE GENERATOR
# ==========================================

st.divider()
st.header("🎙️ AI Voice Generator")

voice_text = st.text_area(
    "Masukkan teks narasi",
    value=st.session_state.generated_script,
    height=180,
    key="voice_text_input"
)

voice_language = st.selectbox(
    "Bahasa suara",
    ["Indonesia", "English"],
    key="voice_language_select"
)

slow_voice = st.checkbox(
    "Gunakan suara lebih lambat",
    key="manual_slow_voice"
)

if st.button("🎧 GENERATE SUARA MANUAL"):
    if not voice_text.strip():
        st.warning("Masukkan teks narasi terlebih dahulu.")
    else:
        try:
            with st.spinner("Membuat audio..."):
                language_code = (
                    "id" if voice_language == "Indonesia" else "en"
                )

                voice_generator = gTTS(
                    text=voice_text,
                    lang=language_code,
                    slow=slow_voice
                )

                voice_buffer = io.BytesIO()
                voice_generator.write_to_fp(voice_buffer)
                voice_data = voice_buffer.getvalue()

            st.audio(voice_data, format="audio/mpeg")

            st.download_button(
                "⬇️ DOWNLOAD AUDIO MP3",
                data=voice_data,
                file_name="narasi_manual.mp3",
                mime="audio/mpeg"
            )

            st.success("Suara berhasil dibuat!")

        except Exception as error:
            st.error("Gagal membuat suara.")
            st.code(str(error))


# ==========================================
# AUTOMATIC CONTENT ENGINE
# ==========================================

st.divider()
st.header("🤖 Automatic Content Engine")

if "auto_content" not in st.session_state:
    st.session_state.auto_content = ""

if "auto_audio" not in st.session_state:
    st.session_state.auto_audio = None

auto_topic = st.text_input(
    "Tema konten otomatis",
    placeholder="Contoh: fakta unik dunia"
)

if st.button("⚡ GENERATE CONTENT OTOMATIS"):
    if not auto_topic.strip():
        st.warning("Masukkan tema konten terlebih dahulu.")
    else:
        try:
            with st.spinner("AI sedang membuat konten dan suara..."):
                prompt = f"""
                Buat konten video pendek.
                Tema: {auto_topic}
                Bahasa: {language}
                Platform: {platform}
                Durasi: {video_duration} detik.

                Format:
                JUDUL:
                HOOK:
                NARASI:
                CAPTION:
                HASHTAGS:
                VISUAL_KEYWORDS:

                Buat narasi yang menarik dan sesuai durasi.
                """

                content = run_gemini(prompt)

                if not content.strip():
                    raise ValueError("AI tidak menghasilkan konten.")

                st.session_state.auto_content = content

                voice_code = "id" if language == "Indonesia" else "en"

                audio = gTTS(
                    text=content,
                    lang=voice_code,
                    slow=False
                )

                audio_buffer = io.BytesIO()
                audio.write_to_fp(audio_buffer)

                st.session_state.auto_audio = (
                    audio_buffer.getvalue()
                )

        except Exception as error:
            st.error("Produksi konten otomatis gagal.")
            st.code(str(error))

if st.session_state.auto_content:
    st.subheader("📝 Hasil Konten")
    st.markdown(st.session_state.auto_content)

if st.session_state.auto_audio:
    st.subheader("🔊 Audio Otomatis")
    st.audio(
        st.session_state.auto_audio,
        format="audio/mpeg"
    )

    st.download_button(
        "⬇️ DOWNLOAD AUDIO OTOMATIS",
        data=st.session_state.auto_audio,
        file_name="audio_otomatis.mp3",
        mime="audio/mpeg"
    )

# ==========================================
# AUTOMATIC VISUAL SEARCH ENGINE
# ==========================================

st.divider()
st.header("🖼️ Automatic Visual Search Engine")

if "auto_image" not in st.session_state:
    st.session_state.auto_image = None

if "image_source" not in st.session_state:
    st.session_state.image_source = ""

if st.session_state.auto_content:

    if st.button("🔍 CARI GAMBAR OTOMATIS"):
        try:
            with st.spinner("Mencari gambar di Wikimedia Commons..."):

                prompt = f"""
                Dari konten berikut, buat 3 kata kunci pencarian
                gambar dalam bahasa Inggris.
                Jawab hanya kata kunci, pisahkan dengan koma.

                {st.session_state.auto_content}
                """

                keywords = run_gemini(prompt)

                search_url = (
                    "https://commons.wikimedia.org/w/api.php"
                )

                search_params = {
                    "action": "query",
                    "generator": "search",
                    "gsrsearch": keywords.strip(),
                    "gsrnamespace": 6,
                    "gsrlimit": 5,
                    "prop": "imageinfo",
                    "iiprop": "url",
                    "iiurlwidth": 1000,
                    "format": "json"
                }

                response = requests.get(
                    search_url,
                    params=search_params,
                    timeout=25,
                    headers={
                        "User-Agent": "AIContentCreator/1.0"
                    }
                )

                response.raise_for_status()
                data = response.json()

                pages = data.get(
                    "query", {}
                ).get("pages", {})

                image_url = None

                for page in pages.values():
                    image_info = page.get("imageinfo", [])

                    if image_info:
                        image_url = (
                            image_info[0].get("thumburl")
                            or image_info[0].get("url")
                        )

                        if image_url:
                            break

                if not image_url:
                    raise ValueError(
                        "Gambar yang sesuai tidak ditemukan."
                    )

                image_response = requests.get(
                    image_url,
                    timeout=30
                )

                image_response.raise_for_status()

                image = Image.open(
                    io.BytesIO(image_response.content)
                ).convert("RGB")

                image_buffer = io.BytesIO()
                image.save(image_buffer, format="JPEG")

                st.session_state.auto_image = (
                    image_buffer.getvalue()
                )

                st.session_state.image_source = image_url

                st.success("Gambar berhasil ditemukan!")

        except Exception as error:
            st.error("Pencarian gambar gagal.")
            st.code(str(error))

if st.session_state.auto_image:
    st.image(
        st.session_state.auto_image,
        caption="Gambar untuk konten otomatis",
        use_container_width=True
    )

    st.caption(
        "Sumber gambar: " + st.session_state.image_source
    )


# ==========================================
# VIDEO PRODUCTION ENGINE
# ==========================================

st.divider()
st.header("🎬 Video Production Engine")

if st.session_state.auto_image and st.session_state.auto_audio:

    if st.button("🎥 PRODUKSI VIDEO MP4", type="primary"):

        video_path = "/tmp/ai_content_video.mp4"
        audio_path = "/tmp/ai_content_audio.mp3"

        try:
            with st.spinner("Sedang merender video..."):

                with open(audio_path, "wb") as audio_file:
                    audio_file.write(
                        st.session_state.auto_audio
                    )

                image = Image.open(
                    io.BytesIO(st.session_state.auto_image)
                ).convert("RGB")

                image = ImageOps.fit(
                    image,
                    (720, 1280),
                    method=Image.Resampling.LANCZOS
                )

                image_path = "/tmp/ai_content_image.jpg"
                image.save(image_path, quality=95)

                audio_clip = AudioFileClip(audio_path)

                video_clip = ImageClip(image_path).with_duration(
                    audio_clip.duration
                ).with_audio(audio_clip)

                video_clip.write_videofile(
                    video_path,
                    fps=24,
                    codec="libx264",
                    audio_codec="aac",
                    logger=None
                )

                video_clip.close()
                audio_clip.close()

            with open(video_path, "rb") as video_file:
                video_bytes = video_file.read()

            st.video(video_bytes)

            st.download_button(
                "⬇️ DOWNLOAD VIDEO MP4",
                data=video_bytes,
                file_name="konten_ai.mp4",
                mime="video/mp4"
            )

            st.success("Video berhasil diproduksi!")

        except Exception as error:
            st.error("Produksi video gagal.")
            st.code(str(error))

else:
    st.info(
        "Buat konten otomatis, audio, dan gambar terlebih dahulu."
    )

# ==========================================
# PUBLISHING CENTER
# ==========================================

st.divider()
st.header("📤 Publishing Center")

st.info(
    "Video yang sudah selesai dapat diunduh dan diunggah "
    "secara manual ke TikTok atau YouTube Shorts."
)

st.subheader("Status Publikasi")

st.write("📱 TikTok: Belum terhubung ke API resmi.")
st.write("▶️ YouTube Shorts: Belum terhubung ke API resmi.")

st.caption(
    "Publikasi otomatis memerlukan integrasi API resmi, "
    "OAuth, dan izin dari masing-masing platform."
)


# ==========================================
# AKTIVITAS SISTEM
# ==========================================

st.divider()
st.subheader("📋 Aktivitas Sistem")

st.caption(
    "Waktu dashboard: "
    + datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)

st.success("Dashboard berhasil dimuat.")

st.divider()

st.caption(
    "AI CONTENT CREATOR | Content Research • Script • Voice • Video"
)
