import streamlit as st

# Pengaturan halaman
st.set_page_config(page_title="Koreksi Nilai Cepat", page_icon="🎯", layout="centered")

# CSS Kustom untuk mempercantik kartu nilai & tampilan
st.markdown("""
<style>
    .kartu-skor {
        padding: 18px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.08);
        margin-bottom: 10px;
    }
    .benar { background-color: #e8f5e9; border: 2px solid #4caf50; color: #1b5e20; }
    .salah { background-color: #ffebee; border: 2px solid #ef5350; color: #b71c1c; }
    .nilai { background-color: #e3f2fd; border: 2px solid #2196f3; color: #0d47a1; }
    .angka { font-size: 32px; font-weight: bold; margin: 5px 0; }
    .label { font-size: 14px; font-weight: 600; text-transform: uppercase; }
    .box-nomor {
        display: inline-block;
        width: 42px;
        padding: 4px;
        margin: 3px;
        border-radius: 6px;
        text-align: center;
        font-size: 12px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Header Aplikasi
st.markdown("<h1 style='text-align: center; color: #1e3a8a;'>🎯 Koreksi Ulangan Otomatis</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Sistem koreksi cepat 40 soal pilihan ganda</p>", unsafe_allow_html=True)
st.divider()

# --- 1. INPUT KUNCI JAWABAN ---
with st.container(border=True):
    st.markdown("**🔑 1. Kunci Jawaban (Isi 1 Kali di Awal)**")
    kunci_input = st.text_input(
        "Kunci Jawaban",
        max_chars=40,
        label_visibility="collapsed",
        placeholder="Ketik 40 huruf kunci jawaban lalu tekan Enter..."
    )
    st.progress(len(kunci_input) / 40, text=f"Terisi: {len(kunci_input)} dari 40 karakter")

# --- 2. INPUT JAWABAN SISWA ---
with st.container(border=True):
    st.markdown("**✍️ 2. Jawaban Siswa (Ketik lalu Enter)**")
    jawaban_input = st.text_input(
        "Jawaban Siswa",
        max_chars=40,
        label_visibility="collapsed",
        placeholder="Ketik 40 huruf jawaban siswa..."
    )
    st.progress(len(jawaban_input) / 40, text=f"Terisi: {len(jawaban_input)} dari 40 karakter")

# --- 3. HASIL KOREKSI ---
if len(kunci_input) == 40 and len(jawaban_input) == 40:
    jumlah_benar = 0
    detail_html = ""
    
    for i in range(40):
        k = kunci_input[i].upper()
        j = jawaban_input[i].upper()
        if k == j:
            jumlah_benar += 1
            detail_html += f"<div class='box-nomor' style='background:#dcfce7; color:#166534; border:1px solid #86efac;'>{i+1}. {j} ✓</div>"
        else:
            detail_html += f"<div class='box-nomor' style='background:#fee2e2; color:#991b1b; border:1px solid #fca5a5;'>{i+1}. {j} ✗</div>"
            
    jumlah_salah = 40 - jumlah_benar
    nilai = (jumlah_benar / 40) * 100

    st.markdown("### 📊 Hasil Koreksi")
    
    # 3 Kartu Skor Berwarna
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"<div class='kartu-skor benar'><div class='label'>✅ Benar</div><div class='angka'>{jumlah_benar}</div></div>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div class='kartu-skor salah'><div class='label'>❌ Salah</div><div class='angka'>{jumlah_salah}</div></div>", unsafe_allow_html=True)
    with col3:
        st.markdown(f"<div class='kartu-skor nilai'><div class='label'>🏆 Nilai Akhir</div><div class='angka'>{nilai:.2f}</div></div>", unsafe_allow_html=True)

    # Rincian per nomor (bisa dibuka/tutup)
    with st.expander("🔍 Lihat Rincian Jawaban Per Nomor (1 - 40)", expanded=True):
        st.markdown(detail_html, unsafe_allow_html=True)

elif len(jawaban_input) > 0 and len(kunci_input) != 40:
    st.warning("⚠️ Isi dulu **Kunci Jawaban** di kotak atas sampai penuh 40 karakter.")
