import warnings
warnings.filterwarnings("ignore")
import pandas
import streamlit as st
from sklearn.tree import DecisionTreeClassifier

# Ini buat bikin tampilannya kayak aplikasi HP, bukan kayak website jadul

st.title("Diagnosa Motor SMK AZZAHRA SEPATAN")
st.write("Selamat Datang Di Bengkel Pak Sumitro Silahkan CEK MOTOR!")

#ini buat ganti warna background
st.markdown("""<style>
    .stApp{
        background-color:#87CEEB;
    }
    </style>
    """,unsafe_allow_html=True)

st.set_page_config(
    
    page_title="Bengkel Pak Sumitro",
    page_icon="🛵",
    layout="centered"
)

#ini logo diluar set_page_config
col1, col2, col3 = st.columns([1, 1, 1])
with col2: st.image("logo.png", width=120)

st.markdown("")
st.markdown("<h1 style='text-align: center; color: #FF4B4B;'>🛵 BENGKEL PAK SUMITRO</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Diagnosa Motor Cepat, Tanpa Bongkar!</p>", unsafe_allow_html=True)
st.divider()

tab1, tab2 = st.tabs(["Diagnosa", "Tentang Saya"])

with tab1:
#Ini metric, angka gede
    m1, m2, m3 = st.columns(3)

with m1:
    st.metric("Total Motor Dicek", "10 Motor")

with m2:
    st.metric("Motor Bagus", "7 Motor")

with m3:
    st.metric("Perlu Servis", "3 Motor")

    st.write("Ini tab Diagnosa, isi Pengukuran Motor disini Voltase Aki : 12.50 Tegangan Busi: 9.50")
    #Taruh semua yang aki, busi, lampu, tombol CEK di sini

with tab2:
    st.write("Halo, Saya Pak Sumitro!")
    st.write("Guru Kelistrikan Sepeda Motor, SMK Azzahra Sepatan,")
    st.write("Aplkasi ii di Buat dari NOL, untuk anak-anak SMK,")

st.set_page_config
#Ini Sidebar, Menu Diri
st.sidebar.image("logo.png", width=100),
st.sidebar.title("Menu Bengkel"),
st.sidebar.write("SMK Azzahra Sepatan"),

menu = st.sidebar.selectbox("Pilih Menu", ["Diagnosa", "Laporan", "TentangSaya"])

st.sidebar.write(f"Kamu Pilih: {menu}")

# Data latih, sama kayak kemarin
data = {
    "voltase_aki": [12.8, 12.6, 12.5, 12.4, 11.0, 10.5, 12.7, 12.5, 11.2],
    "tegangan_busi": [10.5, 10.0, 9.5, 9.8, 7.0, 6.0, 10.2, 9.2, 7.5],
    "lampu": [1, 1, 0, 1, 0, 0, 1, 0, 0],
    "klakson": [1, 1, 0, 1, 0, 0, 1, 0, 0],
    "starter": [1, 1, 1, 1, 0, 0, 1, 1, 0],
    "hasil": ["bagus", "bagus", "perlu servis", "bagus", "soak", "soak", "bagus", "perlu servis", "soak"]
}
df = pandas.DataFrame(data)
X = df[["voltase_aki", "tegangan_busi", "lampu", "klakson", "starter"]]
y = df["hasil"]
model = DecisionTreeClassifier()
model.fit(X, y)

# --- INI TOMBOL-TOMBOLNYA ---
aki = st.number_input("Voltase Aki", value=12.5)
busi = st.number_input("Tegangan Busi", value=9.5)
lampu = st.selectbox("Lampu", [1, 0], format_func=lambda x: "Terang" if x==1 else "Redup")
klakson = st.selectbox("Klakson", [1, 0], format_func=lambda x: "Nyaring" if x==1 else "Pelan")
starter = st.selectbox("Starter", [1, 0], format_func=lambda x: "Gampang" if x==1 else "Susah")

if st.button("🔍 CEK MOTOR SEKARANG", use_container_width=True):
    hasil = model.predict([[aki, busi, lampu, klakson, starter]])[0]
    
    if hasil == "bagus":
        st.success("✅ MOTOR BAGUS - Aman, Gas Terus!")
        st.balloons()
    elif hasil == "perlu servis":
        st.warning("⚠️ PERLU SERVIS - Cek Kabel Lampu / Klakson!")
    else:
        st.error("🆘 AKI SOAK - Segera Ganti Aki!")
