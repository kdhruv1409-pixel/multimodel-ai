import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_api_key(service):
    """Get API key for service"""
    keys = {
        "google": os.getenv("GOOGLE_API_KEY"),
        "openai": os.getenv("OPENAI_API_KEY"),
        "stability": os.getenv("STABILITY_API_KEY"),
        "huggingface": os.getenv("HUGGINGFACE_API_KEY")
    }
    return keys.get(service)

def save_to_session(key, value):
    """Save value to session state"""
    if key not in st.session_state:
        st.session_state[key] = []
    st.session_state[key].append(value)

def show_download_button(content, filename, label="Download"):
    """Show download button for content"""
    st.download_button(
        label=label,
        data=content,
        file_name=filename,
        mime="text/plain" if filename.endswith('.txt') else "application/octet-stream"
    )