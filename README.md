# CyberShield AI

CyberShield AI adalah aplikasi berbasis web yang dirancang untuk membantu pengguna mengenali dan mencegah serangan phishing. Aplikasi ini menyediakan dua fitur utama:

1. **Chatbot FAQ Phishing** - Menjawab pertanyaan-pertanyaan seputar phishing berdasarkan basis pengetahuan yang telah dibangun
2. **Deteksi Phishing dari Gambar** - Menganalisis screenshot website menggunakan model machine learning untuk mendeteksi apakah website tersebut adalah phishing atau legitimate

## Fitur Utama

- Chatbot FAQ dengan basis pengetahuan tentang phishing
- Deteksi phishing berbasis gambar menggunakan model EfficientNet dan KNN
- Antarmuka yang user-friendly dengan tema cyber security
- Riwayat percakapan dengan fitur clear chat

## Struktur Proyek

```
Chatbot/
├── app.py                 # File utama aplikasi
├── constants.py           # Konstanta dan konfigurasi
├── chatbot.py             # Modul chatbot FAQ
├── phishing_detector.py   # Modul deteksi phishing dari gambar
├── utils.py               # Fungsi-fungsi utilitas
├── models/                # Folder model machine learning
│   ├── effnetb3_feat_extractor.h5
│   └── phish_knn_pipeline.joblib
├── data/                  # Folder data
│   └── faq_phishing.csv
└── requirements.txt       # Dependencies
```

## Instalasi

1. Clone repository ini
2. Buat virtual environment (disarankan)
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Pastikan file model dan data berada di lokasi yang benar
5. Jalankan aplikasi:

```bash
streamlit run app.py
```

## Dependencies

Lihat file `requirements.txt` untuk daftar lengkap dependencies.

## Kontribusi

Jika Anda ingin berkontribusi dalam pengembangan proyek ini, silakan buat pull request atau hubungi pengembang.

## Lisensi

Projek ini dibuat untuk tujuan pendidikan dan penelitian.