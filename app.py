import streamlit as st
import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

from src.text_generator import text_generator_page
from src.image_generator import image_generator_page
from src.qr_generator import qr_generator_page
from src.color_extractor import color_extractor_page
from src.audio_generator import audio_generator_page

# Page config
st.set_page_config(
    page_title="CreateAI Suite",
    page_icon="🎨",
    layout="wide"
)

def main():
    st.sidebar.title("🎨 CreateAI Suite")
    
    # Navigation
    page = st.sidebar.selectbox("Choose Generator", [
        "🏠 Home",
        "✍️ Text Generator", 
        "🖼️ Image Generator",
        "📱 QR Generator",
        "🎨 Color Extractor",
        "🔊 Audio Generator"
    ])
    
    # Route pages
    if page == "🏠 Home":
        home_page()
    elif page == "✍️ Text Generator":
        text_generator_page()
    elif page == "🖼️ Image Generator":
        image_generator_page()
    elif page == "📱 QR Generator":
        qr_generator_page()
    elif page == "🎨 Color Extractor":
        color_extractor_page()
    elif page == "🔊 Audio Generator":
        audio_generator_page()

def home_page():
    st.title("🎨 CreateAI - Smart Content Suite")
    st.markdown("### Your All-in-One AI Content Generation Platform")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Features:**
        - ✍️ AI Text Generation
        - 🖼️ Image Creation  
        - 📱 QR Code Generator
        - 🎨 Color Palette Extractor
        - 🔊 Text-to-Speech
        """)
    
    with col2:
        st.info("""
        **Quick Start:**
        1. Choose a generator from sidebar
        2. Enter your requirements
        3. Click generate
        4. Download results
        """)

if __name__ == "__main__":
    main()