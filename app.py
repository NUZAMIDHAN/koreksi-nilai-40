import streamlit as st

st.set_page_config(page_title="Koreksi Nilai Cepat", page_icon="📝")

st.title("📝 Koreksi Nilai Ulangan (40 Soal)")

# --- 1. INPUT KUNCI JAWABAN (1 KALI SAJA) ---
kunci_input = st.text_input(
    "1. Masukkan 40 Kunci Jawaban (cukup isi sekali di awal):",
    max_chars=40,
    placeholder="Ketik 40 huruf kunci jawaban lalu tekan Enter..."
)
st.caption(f"Karakter kunci: {len(kunci_input)} / 40")

st.divider()

# --- 2. INPUT JAWABAN SISWA (BISA TERUS-MENERUS) ---
jawaban_input = st.text_input(
    "2. Masukkan 40 Jawaban Siswa (ketik lalu tekan Enter):",
    max_chars=40,
    placeholder="Ketik 40 huruf jawaban siswa..."
)
st.caption(f"Karakter jawaban: {len(jawaban_input)} / 40")

# --- 3. HASIL OTOMATIS LANGSUNG KELUAR ---
if len(kunci_input) == 40 and len(jawaban_input) == 40:
    jumlah_benar = 0
    for i in range(40):
        if kunci_input[i].upper() == jawaban_input[i].upper():
            jumlah_benar += 1
            
    jumlah_salah = 40 - jumlah_benar
    nilai = (jumlah_benar / 40) * 100

    st.success("Hasil Koreksi:")
    col1, col2, col3 = st.columns(3)
    col1.metric("Jumlah Benar", jumlah_benar)
    col2.metric("Jumlah Salah", jumlah_salah)
    col3.metric("Nilai", f"{nilai:.2f}")

elif len(jawaban_input) > 0 and len(kunci_input) != 40:
    st.warning("⚠️ Pastikan kunci jawaban di atas sudah diisi tepat 40 karakter.")
elif len(jawaban_input) > 0 and len(jawaban_input) != 40:
    st.info(f"Masukkan {40 - len(jawaban_input)} huruf lagi untuk melihat hasil...")