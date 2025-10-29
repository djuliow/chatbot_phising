"""
File konstanta untuk aplikasi CyberShield AI
"""

# Konfigurasi aplikasi
APP_CONFIG = {
    "page_title": "CyberShield AI",
    "page_icon": "🛡️",
    "layout": "centered",
    "initial_sidebar_state": "collapsed"
}

# Styling CSS
CSS_STYLING = """
    <style>
    body {
        background-color: #000000;
        color: #00FF88;
    }
    .title {
        font-size: 40px;
        font-weight: bold;
        color: #00FFAA;
        text-shadow: 0 0 10px #00FFAA;
        text-align: center;
    }
    .subtitle {
        font-size: 22px;
        text-align: center;
        color: #00FF88;
        text-shadow: 0 0 8px #00FF88;
    }
    .section-title {
        font-size: 20px;
        margin-top: 40px;
        color: #00FFAA;
        text-shadow: 0 0 5px #00FFAA;
    }
    .stButton>button {
        background-color: #00FFAA;
        color: black;
        font-weight: bold;
        border-radius: 10px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #00FFCC;
    }
    </style>
"""

# Ukuran gambar untuk model
IMAGE_SIZE = (224, 224)

# Nama file model
MODEL_FILES = {
    "feature_extractor": "effnetb3_feat_extractor.h5",
    "pipeline": "phish_knn_pipeline.joblib"
}

# Warna tema
THEME_COLORS = {
    "primary": "#00FFAA",
    "secondary": "#00FF88",
    "accent": "#00FFCC",
    "background": "#000000",
    "text": "#00FF88"
}

# Placeholder dan label
PLACEHOLDERS = {
    "question_input": "Ketik pertanyaan Anda di sini",
    "upload_image": "Upload Screenshot Website (.jpg / .png)"
}

LABELS = {
    "chat_section": "💬 Tanya Jawab seputar Phishing",
    "image_section": "🖼️ Analisis Screenshot Website"
}

# Footer text
FOOTER_TEXT = "CyberShield AI © 2025 | Dibuat dengan menggunakan Streamlit"