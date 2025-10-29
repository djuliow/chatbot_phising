"""
Modul untuk fitur chatbot FAQ phishing
"""

import streamlit as st
import pandas as pd
import re
from difflib import get_close_matches

@st.cache_data
def load_faq_data():
    """
    Memuat data FAQ dari file CSV
    """
    df = pd.read_csv("data/faq_phishing.csv", sep=";");
    return df

def find_answer(user_question):
    """
    Mencari jawaban terbaik dari FAQ berdasarkan pertanyaan pengguna
    """
    faq_df = load_faq_data()
    
    # Konversi ke huruf kecil untuk pencocokan case-insensitive
    user_question_lower = user_question.lower().strip()
    
    # Coba pencocokan eksak pertama
    for idx, row in faq_df.iterrows():
        if user_question_lower == row['question'].lower():
            return row['answer']
    
    # Lalu coba pencocokan parsial dengan kata kunci
    question_keywords = set(re.split(r'\W+', user_question_lower))
    
    best_match = None
    best_score = 0
    
    for idx, row in faq_df.iterrows():
        faq_question_lower = row['question'].lower()
        faq_keywords = set(re.split(r'\W+', faq_question_lower))
        
        # Hitung kesamaan dengan memeriksa kata kunci yang sama
        common_keywords = question_keywords.intersection(faq_keywords)
        similarity_score = len(common_keywords) / max(len(question_keywords), len(faq_keywords), 1)
        
        # Juga periksa pencocokan substring sebagian
        if user_question_lower in faq_question_lower or faq_question_lower in user_question_lower:
            similarity_score = 0.8  # Skor tinggi untuk pencocokan substring
        
        if similarity_score > best_score:
            best_score = similarity_score
            best_match = row['answer']
    
    # Jika skor kesamaan cukup tinggi, kembalikan jawabannya
    if best_score > 0.3:
        return best_match

    # Jika tidak ditemukan cocokan bagus, kembalikan None
    return None

def display_chat_interface():
    """
    Menampilkan antarmuka chatbot
    """
    # Inisialisasi riwayat chat di session state jika belum ada
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    # Tampilkan riwayat chat
    for chat in st.session_state.chat_history:
        st.write(f"**Anda:** {chat['question']}")
        st.write(f"**CyberShield AI:** {chat['answer']}")
        st.write("---")

    # Fungsi untuk membersihkan riwayat chat
    def clear_chat():
        st.session_state.chat_history = []

    # Form untuk input pertanyaan
    with st.form(key='question_form', clear_on_submit=True):
        col1, col2 = st.columns([13, 1])
        with col1:
            user_input = st.text_input(" ", label_visibility="collapsed", 
                                    placeholder="Ketik pertanyaan Anda di sini")
        with col2:
            submit = st.form_submit_button("➤", type="secondary")

    # Tombol clear
    st.markdown("""
    <style>
    div[data-testid="stVerticalBlock"] > div > button[kind="secondary"] {
        width: 100px !important;
        height: 30px !important;
        padding: 0 10px !important;
        font-size: 14px !important;
        background-color: #00FFAA !important;
        color: black !important;
        border: none !important;
        border-radius: 15px !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        line-height: 1 !important;
        margin-top: 5px !important;
        margin-left: auto !important;
        margin-right: 0 !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.button("Clear", on_click=clear_chat)

    if submit and user_input.strip() != "":
        # Coba cari jawaban dari data FAQ
        answer = find_answer(user_input)
        if answer:
            response = answer
        else:
            # Jika tidak ditemukan jawaban di FAQ, berikan respon generik
            response = "Maaf, saya tidak dapat menemukan jawaban yang sesuai untuk pertanyaan Anda dalam basis pengetahuan kami. Namun, secara umum phishing adalah upaya penipuan untuk mencuri informasi pribadi Anda dengan menyamar sebagai entitas tepercaya dalam komunikasi elektronik."
        
        # Tambahkan ke riwayat chat
        st.session_state.chat_history.append({
            "question": user_input,
            "answer": response
        })
        
        # Tampilkan respons
        st.write(f"**Anda:** {user_input}")
        st.write(f"**CyberShield AI:** {response}")
        st.write("---")
    elif user_input.strip() == "" and submit:
        st.warning("Masukkan pertanyaan terlebih dahulu.")