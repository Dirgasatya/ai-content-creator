slow_voice = st.checkbox(
    "Gunakan suara lebih lambat",
    key="manual_slow_voice"
)

if st.button("GENERATE SUARA MANUAL"):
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
# AKTIVITAS
# ==========================================

st.divider()
st.subheader("📋 Aktivitas Sistem")
st.caption(
    "Waktu dashboard: " +
    datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)
st.success("Dashboard berhasil dimuat.")
