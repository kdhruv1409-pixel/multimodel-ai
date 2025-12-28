import streamlit as st
import qrcode
from PIL import Image
import io
from datetime import datetime

def qr_generator_page():
    """QR Code Generator"""
    st.title("📱 QR Generator")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Input
        data = st.text_input("Enter data:", placeholder="Enter URL, text, phone number, etc.")
        
        # Generate
        if st.button("🔲 Generate", type="primary"):
            if not data:
                st.error("Enter data!")
                return
            
            qr_image = generate_qr_code(data)
            st.session_state.qr_image = qr_image
            st.success("✨ Done!")
    
    with col2:
        # Display
        if 'qr_image' in st.session_state:
            # Convert PIL image to bytes for Streamlit
            img_buffer = io.BytesIO()
            st.session_state.qr_image.save(img_buffer, format='PNG')
            img_bytes = img_buffer.getvalue()
            
            st.image(img_bytes, width=300)
            
            # Download
            st.download_button(
                "📥 Download",
                img_bytes,
                f"qr_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            )
        else:
            st.info("Enter data and generate QR code")

def generate_qr_code(data):
    """Generate QR code"""
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    return qr.make_image(fill_color="black", back_color="white")