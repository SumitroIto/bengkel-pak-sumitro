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

if st.button("CEK MOTOR"):
    hasil = model.predict([[aki, busi, lampu, klakson, starter]])[0]
    st.success(f"HASIL DIAGNOSA: {hasil}")

    if hasil == "bagus":
        st.write("Motor aman, bisa langsung jalan!")
    elif hasil == "perlu servis":
        st.write("Mesin bagus, cek kabel lampu / klakson!")
    else:
        st.write("Aki soak, sebaiknya ganti aki!")

