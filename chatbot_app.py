
import streamlit as st
from PIL import Image
import numpy as np
import joblib
import time
import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input
from tensorflow.keras.preprocessing import image as keras_image

# --- Konfigurasi Halaman dan CSS Kustom ---
st.set_page_config(
    page_title="CyberShield AI",
    page_icon="🛡️",
    layout="centered"
)

# CSS untuk tema terminal hacker
custom_css = """
<style>
    /* General styling */
    body {
        background-color: #000000;
    }
    .stApp {
        background:
            linear-gradient(rgba(0,0,0,0.8), rgba(0,0,0,0.8)),
            url("https://www.shutterstock.com/shutterstock/videos/1059158999/thumb/1.jpg?ip=x480");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    h1, h2, h3, p, .stMarkdown, .uploadedFileName {
        color: #00ff41; /* Neon Green */
        font-family: 'Courier New', Courier, monospace;
        text-shadow: 0 0 5px #00ff41, 0 0 10px #00ff41;
    }
    h1 {
        color: #00b3ff; /* Neon Blue */
        text-shadow: 0 0 8px #00b3ff, 0 0 15px #00b3ff;
        text-align: center;
    }
    h2 {
        font-size: 1.2rem;
        text-align: center;
        color: #cccccc;
        text-shadow: none;
    }

    /* File Uploader */
    .stFileUploader label {
        color: #00b3ff;
        font-size: 1.1rem;
        text-shadow: 0 0 5px #00b3ff;
    }

    /* Image Preview Card */
    .image-card {
        border: 2px solid #00b3ff;
        border-radius: 10px;
        padding: 15px;
        margin-top: 20px;
        margin-bottom: 20px;
        box-shadow: 0 0 15px #00b3ff, inset 0 0 10px #00b3ff;
        background-color: rgba(0, 25, 50, 0.3);
    }
    .image-card img {
        border-radius: 5px;
    }
    .image-card .stImage > div {
        text-align: center;
    }

    /* Result Styling */
    .result-safe {
        color: #00ff41;
        font-size: 1.5rem;
        font-weight: bold;
        text-align: center;
        text-shadow: 0 0 8px #00ff41, 0 0 15px #00ff41;
        animation: glow 1.5s ease-in-out infinite alternate;
    }
    .result-danger {
        color: #ff073a;
        font-size: 1.5rem;
        font-weight: bold;
        text-align: center;
        text-shadow: 0 0 8px #ff073a, 0 0 15px #ff073a;
        animation: glow-danger 1.5s ease-in-out infinite alternate;
    }

    /* Footer */
    footer {
        text-align: center;
        margin-top: 50px;
        color: #888888;
        font-size: 0.8rem;
        text-shadow: none;
    }

    @keyframes glow {
        from { text-shadow: 0 0 5px #00ff41, 0 0 10px #00ff41; }
        to { text-shadow: 0 0 15px #00ff41, 0 0 25px #00ff41; }
    }
    @keyframes glow-danger {
        from { text-shadow: 0 0 5px #ff073a, 0 0 10px #ff073a; }
        to { text-shadow: 0 0 15px #ff073a, 0 0 25px #ff073a; }
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# --- Model Loading (Cached) ---
@st.cache_resource
def load_model_pipeline():
    """Memuat pipeline model k-NN yang telah dilatih."""
    try:
        pipeline = joblib.load('models/phishing_knn_pipeline.joblib')
        return pipeline
    except FileNotFoundError:
        st.error("File model 'phishing_knn_pipeline.joblib' tidak ditemukan di folder 'models/'.")
        st.stop()

@st.cache_resource
def load_feature_extractor():
    """Memuat model MobileNetV2 untuk ekstraksi fitur."""
    base_model = MobileNetV2(
        weights='imagenet',
        include_top=False,
        input_shape=(224, 224, 3),
        pooling='avg'
    )
    return base_model

# --- Fungsi Helper ---
def extract_features(image_pil):
    """
    Mempersiapkan gambar dan mengekstrak fitur menggunakan MobileNetV2.
    """
    # Resize dan konversi ke RGB
    img = image_pil.resize((224, 224))
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    # Ubah ke array dan preprocess
    img_array = keras_image.img_to_array(img)
    img_array_expanded = np.expand_dims(img_array, axis=0)
    preprocessed_img = preprocess_input(img_array_expanded)
    
    # Ekstrak fitur
    feature_extractor = load_feature_extractor()
    features = feature_extractor.predict(preprocessed_img, verbose=0)
    
    # Ratakan fitur untuk input ke pipeline
    return features.flatten().reshape(1, -1)

def typing_effect(text, placeholder, speed=0.03):
    """Menampilkan teks dengan efek ketikan."""
    output = ""
    for char in text:
        output += char
        placeholder.markdown(output, unsafe_allow_html=True)
        time.sleep(speed)

# --- UI Aplikasi ---
st.markdown("<h1>🛡️ CyberShield AI</h1>", unsafe_allow_html=True)
st.markdown("<h2>Phishing Detection Chatbot using k-NN Model</h2>", unsafe_allow_html=True)

# Area Upload
uploaded_file = st.file_uploader(
    "Upload Screenshot Website (.jpg / .png)",
    type=["jpg", "png"]
)

# Memuat model utama
pipeline = load_model_pipeline()

if uploaded_file is not None:
    # Tampilkan pratinjau gambar dalam card
    image = Image.open(uploaded_file)
    st.markdown('<div class="image-card">', unsafe_allow_html=True)
    st.image(image, caption='Screenshot Diunggah', use_column_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Proses prediksi saat gambar diunggah
    with st.spinner('Menganalisis gambar dengan Model AI...'):
        try:
            # Ekstrak fitur dari gambar
            image_features = extract_features(image)
            
            # Lakukan prediksi
            prediction = pipeline.predict(image_features)
            prediction_proba = pipeline.predict_proba(image_features)

        except Exception as e:
            st.error(f"Terjadi kesalahan saat pemrosesan gambar: {e}")
            st.stop()

    st.write("---")
    st.subheader("Hasil Analisis Chatbot:")
    
    result_placeholder = st.empty()
    
    # Tampilkan hasil dengan efek ketikan
    if prediction[0] == 0:
        confidence = prediction_proba[0][0] * 100
        message = f'<p class="result-safe">✅ Aman: Website Legitimate (Confidence: {confidence:.2f}%)</p>'
        typing_effect(message, result_placeholder)
    else:
        confidence = prediction_proba[0][1] * 100
        message = f'<p class="result-danger">⚠️ Bahaya: Website Phishing Terdeteksi (Confidence: {confidence:.2f}%)</p>'
        typing_effect(message, result_placeholder)

# --- Footer ---
st.markdown(
    "<footer>CyberShield AI © 2025 — Powered by k-NN Machine Learning</footer>",
    unsafe_allow_html=True
)
