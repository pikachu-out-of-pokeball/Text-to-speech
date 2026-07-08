import streamlit as st
from gtts import gTTS
import io

st.set_page_config(page_title="Text to Speech", page_icon="🔊")

st.title("🔊 Text to Speech")
st.markdown("Type a line and I'll read it out loud.")

text_input = st.text_input("Your line:", placeholder="e.g. Hello, this is a test of text to speech.")

if st.button("Generate Speech"):
    if not text_input.strip():
        st.warning("Please type something first.")
    else:
        try:
            tts = gTTS(text=text_input, lang='en')
            buffer = io.BytesIO()
            tts.write_to_fp(buffer)
            buffer.seek(0)

            st.audio(buffer, format="audio/mp3")
            st.download_button(
                "Download MP3",
                data=buffer,
                file_name="speech.mp3",
                mime="audio/mp3"
            )
        except Exception as e:
            st.error(f"Speech generation failed: {e}")
