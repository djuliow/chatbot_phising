"""
Aplikasi utama CyberShield AI
"""

import streamlit as st

# Import modul-modul yang telah dibuat
from utils import setup_page_config, apply_styling, display_header, display_footer
from chatbot import display_chat_interface
from phishing_detector import display_image_detection, load_all_models

# Setup konfigurasi halaman
setup_page_config()

# Terapkan styling
apply_styling()

# Tampilkan header
display_header()

# Load model untuk deteksi gambar
feature_extractor, pipeline = load_all_models()

if feature_extractor is not None and pipeline is not None:
    st.success("✅ Model siap digunakan!")

# Tampilkan antarmuka chatbot
display_chat_interface()

# Tampilkan antarmuka deteksi gambar
display_image_detection()

# Tampilkan footer
display_footer()