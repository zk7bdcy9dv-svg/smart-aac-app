import streamlit as st
from gtts import gTTS
import os

st.set_page_config(page_title="Smart AAC", layout="centered")

# CSS untuk Button Warna & Layout Card
st.markdown("""
    <style>
    /* Styling Dasar */
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        font-weight: bold;
        border: none;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
    }
    /* Warna Kategori (Fitzgerald Key) */
    .btn-subjek>div>button { background-color: #FFF9C4 !important; color: #5D4037 !important; } /* Kuning */
    .btn-aksi>div>button { background-color: #C8E6C9 !important; color: #1B5E20 !important; }   /* Hijau */
    .btn-objek>div>button { background-color: #BBDEFB !important; color: #0D47A1 !important; }   /* Biru */
    
    /* Hover Effect */
    .stButton>button:hover { transform: scale(1.05); transition: 0.2s; }
    </style>
""", unsafe_allow_html=True)

if 'kalimat' not in st.session_state:
    st.session_state.kalimat = []

def tambah_kata(kata):
    st.session_state.kalimat.append(kata)

# --- HEADER & DISPLAY ---
st.title("🧩 Smart Builder")

# Display Kalimat yang lebih cantik
st.markdown(f"""
    <div style="background-color: #f8f9fa; padding: 20px; border-radius: 15px; border-left: 10px solid #FF4B4B; margin-bottom: 20px;">
        <h2 style="margin:0; color: #333;">{' '.join(st.session_state.kalimat) if st.session_state.kalimat else '...'}</h2>
    </div>
""", unsafe_allow_html=True)

col_ctrl1, col_ctrl2, col_ctrl3 = st.columns([1,1,1])
with col_ctrl1:
    if st.button("🗑️ Hapus"):
        st.session_state.kalimat = []
        st.rerun()
with col_ctrl2:
    if st.button("⬅️ Back"):
        if st.session_state.kalimat:
            st.session_state.kalimat.pop()
            st.rerun()
with col_ctrl3:
    if st.button("🔊 Putar"):
        teks = " ".join(st.session_state.kalimat)
        if teks:
            tts = gTTS(text=teks, lang='id')
            tts.save("suara.mp3")
            st.audio("suara.mp3", format="audio/mp3", autoplay=True)

st.divider()

# --- GRID KATA (LOGIKA SMART BUILDER) ---

# 1. Kategori Subjek (Kuning)
st.subheader("👤 Siapa?")
c1, c2 = st.columns(2)
with c1:
    st.markdown('<div class="btn-subjek">', unsafe_allow_html=True)
    if st.button("SAYA", key="btn_saya"): tambah_kata("Saya"); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="btn-subjek">', unsafe_allow_html=True)
    if st.button("IBU", key="btn_ibu"): tambah_kata("Ibu"); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# 2. Kategori Aksi/Keinginan (Hijau)
st.subheader("💡 Mau Apa?")
c3, c4 = st.columns(2)
with c3:
    st.markdown('<div class="btn-aksi">', unsafe_allow_html=True)
    if st.button("MAU", key="btn_mau"): tambah_kata("mau"); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
with c4:
    st.markdown('<div class="btn-aksi">', unsafe_allow_html=True)
    if st.button("MINTA", key="btn_minta"): tambah_kata("minta"); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# 3. Kategori Aktivitas (Biru + Gambar)
st.subheader("🍱 Aktivitas")
c5, c6 = st.columns(2)
with c5:
    if os.path.exists("assets/makan.png"):
        st.image("assets/makan.png", width=120)
    st.markdown('<div class="btn-objek">', unsafe_allow_html=True)
    if st.button("MAKAN", key="btn_makan"): tambah_kata("makan"); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
with c6:
    if os.path.exists("assets/minum.png"):
        st.image("assets/minum.png", width=120)
    st.markdown('<div class="btn-objek">', unsafe_allow_html=True)
    if st.button("MINUM", key="btn_minum"): tambah_kata("minum"); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)