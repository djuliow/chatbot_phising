"""
Modul untuk deteksi phishing menggunakan gambar screenshot
"""

import streamlit as st
import numpy as np
import tensorflow as tf
from tensorflow.keras.applications.efficientnet import preprocess_input
from tensorflow.keras.preprocessing import image
from tensorflow.keras.models import load_model
from joblib import load
from PIL import Image as PILImage

@st.cache_resource
def load_all_models():
    """
    Memuat semua model yang dibutuhkan untuk deteksi phishing
    """
    try:
        feature_extractor = load_model("models/effnetb3_feat_extractor.h5", compile=False)
        pipeline = load("models/phish_knn_pipeline.joblib")
        return feature_extractor, pipeline
    except Exception as e:
        st.error(f"❌ Gagal memuat model: {e}")
        return None, None

def analyze_image(uploaded_file):
    """
    Menganalisis gambar screenshot untuk mendeteksi phishing
    """
    feature_extractor, pipeline = load_all_models()

    if feature_extractor is None or pipeline is None:
        st.error("Model belum dimuat dengan benar.")
        return

    try:
        # Muat dan ubah ukuran gambar
        img = PILImage.open(uploaded_file).convert("RGB")
        IMAGE_SIZE = (224, 224)
        img_resized = img.resize(IMAGE_SIZE)
        img_array = image.img_to_array(img_resized)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = preprocess_input(img_array)

        # Ekstraksi fitur
        features = feature_extractor.predict(img_array, verbose=0)
        features_flat = features.flatten().reshape(1, -1)

        # Muat pipeline
        scaler = pipeline["scaler"]
        pca = pipeline["pca"]
        knn = pipeline["knn"]
        label_encoder = pipeline["label_encoder"]

        X_scaled = scaler.transform(features_flat)
        X_pca = pca.transform(X_scaled)

        # Prediksi
        probs = knn.predict_proba(X_pca)
        pred_idx = np.argmax(probs, axis=1)[0]
        label = label_encoder.inverse_transform([pred_idx])[0]
        confidence = probs[0][pred_idx] * 100

        # Output hasil prediksi
        if label.lower() == "phishing":
            st.error(f"🚨 Prediksi: **PHISHING** ({confidence:.2f}%)")
        else:
            st.success(f"✅ Prediksi: **LEGITIMATE** ({confidence:.2f}%)")

    except Exception as e:
        st.error(f"Terjadi error saat prediksi: {e}")

def display_image_detection():
    """
    Menampilkan antarmuka deteksi phishing dari gambar
    """
    st.markdown('<div class="section-title">🖼️ Analisis Screenshot Website</div>', unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Upload Screenshot Website (.jpg / .png)", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        img = PILImage.open(uploaded_file).convert("RGB")
        st.image(img, caption="Screenshot diunggah", use_container_width=True)

        if st.button("🔍 Analisis Gambar"):
            analyze_image(uploaded_file)