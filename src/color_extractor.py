import streamlit as st
from colorthief import ColorThief
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
import os

def color_extractor_page():
    """Color Palette Extractor"""
    st.title("🎨 Color Palette Extractor")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        uploaded_file = st.file_uploader("Upload Image", type=['png', 'jpg', 'jpeg'])
        
        if uploaded_file:
            st.image(Image.open(uploaded_file), width=200)
            num_colors = st.slider("Colors", 1, 10, 5)
            
            if st.button("🎨 Extract", type="primary"):
                try:
                    colors = extract_colors(uploaded_file, num_colors)
                    st.session_state.colors = colors
                    st.success("✨ Done!")
                except Exception as e:
                    st.error(f"Error: {e}")
    
    with col2:
        if 'colors' in st.session_state:
            colors = st.session_state.colors
            
            # Palette visualization
            fig, ax = plt.subplots(figsize=(8, 2))
            palette = np.array([colors]).astype(np.uint8)
            ax.imshow(palette, aspect='auto')
            ax.set_xticks(range(len(colors)))
            ax.set_xticklabels([f'#{"%02x%02x%02x" % c}' for c in colors])
            ax.set_yticks([])
            st.pyplot(fig)
            
            # Color list
            for i, color in enumerate(colors):
                hex_color = '#%02x%02x%02x' % color
                st.markdown(f"**{i+1}.** RGB{color} | {hex_color}")
            
            # Download
            palette_text = "\n".join([f"Color {i+1}: RGB{color} | {'#%02x%02x%02x' % color}" 
                                    for i, color in enumerate(colors)])
            st.download_button("📥 Download", palette_text, "colors.txt")
        else:
            st.info("Upload image to extract colors")

def extract_colors(uploaded_file, num_colors):
    """Extract colors using ColorThief"""
    temp_path = f"temp_{uploaded_file.name}"
    
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    color_thief = ColorThief(temp_path)
    
    # Get dominant color if only 1 requested, otherwise get palette
    if num_colors == 1:
        dominant_color = color_thief.get_color(quality=1)
        palette = [dominant_color]
    else:
        # Get palette with requested count (ColorThief handles minimum internally)
        palette = color_thief.get_palette(color_count=num_colors, quality=1)
        # Trim to exact number requested
        palette = palette[:num_colors]
    
    os.remove(temp_path)
    return palette