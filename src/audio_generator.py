import streamlit as st
from gtts import gTTS
import io
import requests
from datetime import datetime

def audio_generator_page():
    """Audio Generator with Translation"""
    st.title("🔊 Audio Generator")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        text = st.text_area("Text to Speech", placeholder="Enter text in any language...", height=100)
        language = st.selectbox("Translate & Speak in", [
            ("English", "en"), ("Spanish", "es"), ("French", "fr"),
            ("German", "de"), ("Italian", "it"), ("Portuguese", "pt"), ("Hindi", "hi")
        ], format_func=lambda x: x[0])
        speed = st.selectbox("Speed", [("Normal", False), ("Slow", True)], format_func=lambda x: x[0])
        
        if st.button("🔊 Generate", type="primary"):
            if not text.strip():
                st.error("Enter text first!")
                return
            
            with st.spinner("Processing..."):
                try:
                    audio_bytes, translated_text = generate_audio(text, language[1], speed[1])
                    st.session_state.audio = audio_bytes
                    st.session_state.translated = translated_text
                    st.session_state.original = text
                    st.success("✨ Done!")
                except Exception as e:
                    st.error(f"Error: {e}")
    
    with col2:
        if 'audio' in st.session_state:
            if st.session_state.translated != st.session_state.original:
                st.text_area("Translated:", st.session_state.translated, height=60, disabled=True)
            
            st.audio(st.session_state.audio, format='audio/mp3')
            st.download_button("📥 Download", st.session_state.audio, 
                             f"audio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3", "audio/mp3")
        else:
            st.info("Generated audio will appear here")

def translate_text(text, target_lang):
    """Translate using Google API"""
    try:
        response = requests.get("https://translate.googleapis.com/translate_a/single", 
                              params={'client': 'gtx', 'sl': 'auto', 'tl': target_lang, 'dt': 't', 'q': text}, 
                              timeout=10)
        return response.json()[0][0][0] if response.status_code == 200 else text
    except:
        return text

def generate_audio(text, language, slow):
    """Translate and generate audio"""
    translated = translate_text(text, language)
    tts = gTTS(text=translated, lang=language, slow=slow)
    buffer = io.BytesIO()
    tts.write_to_fp(buffer)
    buffer.seek(0)
    return buffer.read(), translated