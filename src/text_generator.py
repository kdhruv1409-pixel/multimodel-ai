import streamlit as st
import google.generativeai as genai
from datetime import datetime
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import get_api_key, show_download_button

def text_generator_page():
    st.title("✍️ AI Text Generator")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Input form
        topic = st.text_input("Topic", placeholder="What to write about?")
        content_type = st.selectbox("Type", ["Blog Post", "Email", "Social Post", "Article"])
        tone = st.selectbox("Tone", ["Professional", "Casual", "Friendly", "Academic"])
        length = st.selectbox("Length", ["Short", "Medium", "Long"])
        
        if st.button("Generate", type="primary"):
            if not topic:
                st.error("Please enter a topic")
                return
                
            if not get_api_key("google"):
                st.error("Google API key not found!")
                return
            
            with st.spinner("Generating..."):
                try:
                    result = generate_text(topic, content_type, tone, length)
                    st.session_state.generated_text = result
                    st.success("Generated!")
                except Exception as e:
                    st.error(f"Error: {e}")
    
    with col2:
        # Output area
        if 'generated_text' in st.session_state:
            text = st.session_state.generated_text
            st.text_area("Generated Content", text, height=300)
            
            col1_btn, col2_btn = st.columns(2)
            with col1_btn:
                show_download_button(
                    text, 
                    f"content_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                )
            with col2_btn:
                st.metric("Words", len(text.split()))
        else:
            st.info("Configure settings and generate content")

def generate_text(topic, content_type, tone, length):
    """Generate text using Google Gemini"""
    genai.configure(api_key=get_api_key("google"))
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # Create prompt
    length_map = {"Short": "100-200", "Medium": "300-500", "Long": "600-800"}
    
    prompt = f"""
    Write a {content_type.lower()} about "{topic}".
    Tone: {tone}
    Length: {length_map[length]} words
    
    Make it engaging and well-structured.
    """
    
    response = model.generate_content(prompt)
    return response.text