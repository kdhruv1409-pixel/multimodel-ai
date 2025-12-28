import streamlit as st
import os
import sys
from datetime import datetime

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import get_api_key
from huggingface_hub import InferenceClient

def image_generator_page():
    """AI Image Generator"""
    st.title("🖼️ AI Image Generator")
    
    # Check API key
    api_key = get_api_key("huggingface")
    if not api_key:
        st.error("❌ Need Hugging Face API key in .env file")
        st.stop()
    
    # Layout
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Input
        prompt = st.text_input("Describe your image:", placeholder="A sunset over mountains")
        style = st.selectbox("Style:", ["Realistic", "Artistic", "Cartoon"])
        
        # Generate
        if st.button("🎨 Generate", type="primary"):
            if not prompt:
                st.error("Enter a description!")
                return
            
            with st.spinner("Generating..."):
                try:
                    image = generate_image(prompt, style, api_key)
                    st.session_state.generated_image = image
                    st.session_state.image_prompt = prompt
                    st.success("✨ Done!")
                except Exception as e:
                    st.error(f"Error: {e}")
    
    with col2:
        # Display
        if 'generated_image' in st.session_state:
            st.image(st.session_state.generated_image, caption=st.session_state.image_prompt)
            
            # Download
            import io
            img_buffer = io.BytesIO()
            st.session_state.generated_image.save(img_buffer, format='PNG')
            st.download_button(
                "📥 Download",
                img_buffer.getvalue(),
                f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png",
                "image/png"
            )
        else:
            st.info("Generated images will appear here")

def generate_image(prompt, style, api_key):
    """Generate image using Hugging Face XL model"""
    enhanced_prompt = f"{prompt}, {style.lower()} style"
    
    # Use only the best XL model
    client = InferenceClient(api_key=api_key)
    image = client.text_to_image(enhanced_prompt, model="stabilityai/stable-diffusion-xl-base-1.0")
    
    return image