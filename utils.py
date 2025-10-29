"""
Fungsi-fungsi utilitas untuk aplikasi CyberShield AI
"""

import streamlit as st
from constants import APP_CONFIG, CSS_STYLING

def setup_page_config():
    """
    Mengatur konfigurasi halaman Streamlit
    """
    st.set_page_config(
        page_title=APP_CONFIG["page_title"],
        page_icon=APP_CONFIG["page_icon"],
        layout=APP_CONFIG["layout"],
        initial_sidebar_state=APP_CONFIG["initial_sidebar_state"]
    )

def apply_styling():
    """
    Menerapkan styling CSS ke aplikasi
    """
    st.markdown(CSS_STYLING, unsafe_allow_html=True)

def display_header():
    """
    Menampilkan header aplikasi
    """
    st.markdown('<div class="title">🛡️ CyberShield AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Phishing Detection & FAQ Chatbot</div>', unsafe_allow_html=True)
    st.write("")

def display_footer():
    """
    Menampilkan footer aplikasi
    """
    from constants import FOOTER_TEXT
    
    st.markdown(f"""
    <hr>
    <div style='text-align: center; font-size: 14px; color: #00FFAA;'>
    {FOOTER_TEXT}
    </div>
    """, unsafe_allow_html=True)

def display_model_status():
    """
    Menampilkan status kesiapan model
    """
    from phishing_detector import load_all_models
    feature_extractor, pipeline = load_all_models()
    
    if feature_extractor is not None and pipeline is not None:
        st.success("✅ Model siap digunakan!")