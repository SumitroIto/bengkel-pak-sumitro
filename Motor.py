import streamlit as st
import pandas as pd
import numpy as np
import time
import random
from datetime import datetime
from collections import deque
import matplotlib.pyplot as plt
import serial
import serial.tools.list_ports
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO

# ===================== KONFIGURASI HALAMAN =====================
st.set_page_config(
    page_title="Diagnosa Motor FI | SMK TSM",
    page_icon="🏍️",
    layout="wide"
)

#ini buat ganti warna background

st.markdown("""<style>
    .stApp{
        background-color:;
    }
    .stApp > header {
            background-color: transparent;
    }
    </style>
    """,unsafe_allow_html=True)

# ===================== DATABASE KODE KERUSAKAN =====================
DTC_DATABASE = {
    "P0105": {
        "judul": "Masalah Sensor MAP (Tekanan Manifold Absolut)",
        "penjelasan": "Nilai tekanan manifold tidak masuk batas normal ECU",
        "langkah": [
            "1. Periksa selang vakum MAP apakah bocor / terlepas",
            "2. Cek konektor sensor MAP ada karat / kabel putus",
            "3. Ukur tegangan supply sensor MAP",
            "4. Bandingkan nilai output sensor MAP dengan buku servis motor"
        ]
    },
    "P0110": {
        "judul": "Masalah Sensor IAT (Suhu Udara Masuk)",
        "penjelasan": "Nilai suhu udara masuk tidak logis bagi ECU",
        "langkah": [
            "1. Bersihkan konektor IAT",
            "2. Ukur hambatan sensor IAT",
            "3. Periksa kabel dari sensor menuju ECU"
        ]
    },
    "P0120": {
        "judul": "Masalah Sensor TPS (Posisi Katup Gas)",
        "penjelasan": "Sinyal posisi throttle tidak konsisten",
        "langkah": [
            "1. Cek settingan idle dan posisi TPS",
            "2. Ukur tegangan output TPS secara bertahap saat putar gas",
            "3. Cek tidak ada kabel short ke ground / +"
        ]
    },
    "P0130": {
        "judul": "Masalah Sensor O2 / Lambda",
        "penjelasan": "Sinyal sensor oksigen tidak terdeteksi normal",
        "langkah": [
            "1. Panaskan mesin sampai suhu kerja normal",
            "2. Cek kabel pemanas sensor lambda",
            "3. Cek tidak ada kebocoran knalpot sebelum sensor O2"
        ]
    },
    "P0201": {
        "judul": "Masalah Sirkuit Injektor Silinder 1",
        "penjelasan": "ECU tidak mendeteksi sirkuit injektor dengan benar",
        "langkah": [
            "1. Cek konektor injektor",
            "2. Ukur hambatan kumparan injektor",
            "3. Cek kabel dari injektor ke ECU"
        ]
    },
    "P0335": {
        "judul": "Masalah Sensor Crankshaft / Pick Up",
        "penjelasan": "Sinyal putaran poros engkol hilang / lemah",
        "langkah": [
            "1. Bersihkan celah sensor pick up",
            "2. Ukur hambatan pick up",
            "3. Cek kabel yang terkelupas di dekat blok mesin"
        ]
    },
    "P0560": {
        "judul": "Tegangan Sistem Baterai Tidak Normal",
        "penjelasan": "Tegangan sistem terlalu rendah / terlalu tinggi",
        "langkah": [
            "1. Cek kondisi aki",
            "2. Cek kinerja regulator rectifier",
            "3. Cek kabel massa utama kendaraan"
        ]
    }
}

# ===================== INISIALISASI SESI =====================
if 'data_rpm' not in st.session_state:
    st.session_state.data_rpm = []
    st.session_state.data_suhu = []
    st.session_state.data_tps = []
    st.session_state.data_map = []
    st.session_state.dtc_list = []
    st.session_state.simulasi_aktif = False
    st.session_state.logs = []

# ===================== JUDUL UTAMA =====================
st.title("🏍️ APLIKASI DIAGNOSA MOTOR INJEKSI (FI)")
st.subheader("Sistem Diagnosa & Pemantauan Parameter Mesin — SMK TSM")
st.divider()

# ===================== SIDEBAR: KONEKSI SERIAL =====================

st.markdown("""
    <style>
        [data-testid="stSidebar"] {
        background-color: #d4edda;  /* Ganti dengan warna yang kamu suka */
        }
    </style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("🔌 Koneksi Serial")
    ports = serial.tools.list_ports.comports()
    port_list = [p.device for p in ports]
    selected_port = st.selectbox("Pilih Port COM", ["-- Pilih Port --"] + port_list)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔗 Hubungkan"):
            if selected_port != "-- Pilih Port --":
                st.success(f"Terhubung ke {selected_port}")
                st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ Terhubung ke {selected_port}")
            else:
                st.warning("Pilih port terlebih dahulu")
    with col2:
        if st.button("🔌 Putuskan"):
            st.info("Koneksi diputus")
            st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] 🔌 Koneksi serial diputus")
    
    st.info("⚠️ Catatan: Ini adalah template koneksi. Protokol ECU berbeda tiap merk motor.")
    st.divider()
    st.header("📋 Kepanjangan Istilah")
    st.markdown("""
    - **FI** = Fuel Injection
    - **ECU** = Electronic Control Unit
    - **DTC** = Diagnostic Trouble Code
    - **RPM** = Putaran per Menit
    - **MAP** = Tekanan Manifold
    - **TPS** = Posisi Katup Gas
    - **IAT** = Suhu Udara Masuk
    """)

# ===================== TAB UTAMA =====================
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Dashboard & Grafik",
    "⚠️ Kode Kerusakan (DTC)",
    "📄 Laporan & Log",
    "ℹ️ Panduan"
])

# ========== TAB 1: DASHBOARD & GRAFIK ==========
with tab1:
    col_status = st.container()
    col1, col2, col3, col4 = st.columns(4)
    col5, col6, col7 = st.columns(3)
    
    # Tombol Kontrol
    ctrl_col1, ctrl_col2, ctrl_col3 = st.columns([1,1,2])
    with ctrl_col1:
        if st.button("▶ Mulai Simulasi", type="primary"):
            st.session_state.simulasi_aktif = True
            st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ Simulasi dimulai")
    with ctrl_col2:
        if st.button("⏹ Berhenti Simulasi"):
            st.session_state.simulasi_aktif = False
            st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] ⏹ Simulasi dihentikan")
    
    st.divider()
    
    # Update data simulasi
    if st.session_state.simulasi_aktif:
        rpm = random.randint(1100, 3800)
        suhu = round(33 + random.uniform(0, 45), 1)
        tps = round(random.uniform(2.0, 78.0), 1)
        map_val = round(random.uniform(98, 107), 1)
        tegangan = round(random.uniform(12.4, 14.3), 2)
        injektor = round(random.uniform(1.8, 5.2), 2)
        iat = round(28 + random.uniform(-3, 12), 1)
        
        # Simpan untuk grafik (maks 30 data)
        if len(st.session_state.data_rpm) >= 30:
            st.session_state.data_rpm.pop(0)
            st.session_state.data_suhu.pop(0)
            st.session_state.data_tps.pop(0)
            st.session_state.data_map.pop(0)
        
        st.session_state.data_rpm.append(rpm)
        st.session_state.data_suhu.append(suhu)
        st.session_state.data_tps.append(tps)
        st.session_state.data_map.append(map_val)
    else:
        rpm = 0
        suhu = 32.0
        tps = 0.0
        map_val = 101.0
        tegangan = 12.6
        injektor = 2.1
        iat = 30.0
    
    # Tampilkan Nilai Sensor
    with col1:
        st.metric("🔄 RPM Mesin", f"{rpm} rpm")
    with col2:
        st.metric("🌡️ Suhu Mesin", f"{suhu} °C")
    with col3:
        st.metric("🚦 TPS", f"{tps} %")
    with col4:
        st.metric("💨 Tekanan MAP", f"{map_val} kPa")
    with col5:
        st.metric("🔋 Tegangan Aki", f"{tegangan} Volt")
    with col6:
        st.metric("⚡ Pulsa Injektor", f"{injektor} ms")
    with col7:
        st.metric("🌬️ Suhu Udara Masuk", f"{iat} °C")
    
    st.divider()
    
    # GRAFIK
    st.subheader("📈 Grafik Realtime Parameter")
    if len(st.session_state.data_rpm) > 0:
        fig, ax = plt.subplots(figsize=(12, 5))
        ax.plot(st.session_state.data_rpm, color='red', label='RPM', linewidth=2)
        ax.plot(st.session_state.data_suhu, color='blue', label='Suhu (°C)', linewidth=2)
        ax.plot(st.session_state.data_tps, color='green', label='TPS (%)', linewidth=2)
        ax.plot(st.session_state.data_map, color='orange', label='MAP (kPa)', linewidth=2)
        ax.set_xlabel("Pembacaan ke-")
        ax.set_ylabel("Nilai")
        ax.set_title("Pemantauan Parameter Mesin FI")
        ax.legend(loc='upper left')
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
    else:
        st.info("Klik ▶ Mulai Simulasi untuk menampilkan grafik")

# ========== TAB 2: KODE KERUSAKAN ==========
with tab2:
    st.subheader("⚠️ Pembacaan Kode Kerusakan (DTC)")
    
    col_dtc1, col_dtc2 = st.columns(2)
    with col_dtc1:
        if st.button("🔍 Baca Kode Kerusakan", type="primary"):
            jumlah = random.randint(0, 3)
            list_kode = list(DTC_DATABASE.keys())
            st.session_state.dtc_list = []
            for _ in range(jumlah):
                kode = random.choice(list_kode)
                if kode not in st.session_state.dtc_list:
                    st.session_state.dtc_list.append(kode)
            st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] 🔍 Dibaca {len(st.session_state.dtc_list)} kode kerusakan")
    
    with col_dtc2:
        if st.button("🗑️ Hapus Kode Kerusakan"):
            st.session_state.dtc_list = []
            st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ Kode kerusakan dihapus / Reset MIL")
            st.success("Semua kode kerusakan berhasil dihapus!")
    
    st.divider()
    
    # Tampilkan Tabel DTC
    if st.session_state.dtc_list:
        data_dtc = []
        for kd in st.session_state.dtc_list:
            info = DTC_DATABASE[kd]
            data_dtc.append({
                "Kode DTC": kd,
                "Keterangan": info["judul"]
            })
        df_dtc = pd.DataFrame(data_dtc)
        st.table(df_dtc)
        
        # Detail & Troubleshooting
        st.subheader("🔧 Panduan Penanganan")
        for kd in st.session_state.dtc_list:
            info = DTC_DATABASE[kd]
            with st.expander(f"📋 {kd} — {info['judul']}"):
                st.write(f"**Penjelasan:** {info['penjelasan']}")
                st.write("**Langkah Penanganan:**")
                for langkah in info["langkah"]:
                    st.write(langkah)
    else:
        st.success("✅ Tidak ada kode kerusakan yang terdeteksi")

# ========== TAB 3: LAPORAN & LOG ==========
with tab3:
    st.subheader("📜 Log Aktivitas")
    if st.session_state.logs:
        for log in reversed(st.session_state.logs):
            st.text(log)
    else:
        st.info("Belum ada aktivitas yang tercatat")
    
    st.divider()
    st.subheader("💾 Simpan Data Diagnosa")
    
    # Data untuk disimpan
    data_sensor = {
        "Waktu": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "RPM": rpm,
        "Suhu_Mesin": suhu,
        "TPS": tps,
        "MAP": map_val,
        "Tegangan_Aki": tegangan,
        "Pulsa_Injektor": injektor,
        "IAT": iat
    }
    df_export = pd.DataFrame([data_sensor])
    
    # Download CSV
    csv = df_export.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Unduh Log sebagai CSV",
        data=csv,
        file_name=f"log_diagnosa_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv"
    )
    
    st.divider()
    st.subheader("📄 Cetak Laporan PDF")
    if st.button("🖨️ Buat Laporan PDF"):
        buffer = BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        lebar, tinggi = A4
        
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(lebar/2, tinggi - 50, "LAPORAN HASIL DIAGNOSA MOTOR FI")
        
        c.setFont("Helvetica", 12)
        c.drawString(50, tinggi - 90, f"Waktu Pemeriksaan: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        
        y = tinggi - 130
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, "📊 Data Sensor")
        y -= 25
        c.setFont("Helvetica", 11)
        
        for k, v in data_sensor.items():
            c.drawString(60, y, f"{k}:  {v}")
            y -= 20
        
        if st.session_state.dtc_list:
            y -= 15
            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, y, "⚠️ Kode Kerusakan yang Ditemukan:")
            y -= 25
            c.setFont("Helvetica", 11)
            for kd in st.session_state.dtc_list:
                c.drawString(60, y, f"{kd} — {DTC_DATABASE[kd]['judul']}")
                y -= 20
        else:
            y -= 15
            c.setFont("Helvetica", 11)
            c.drawString(50, y, "✅ Tidak ada kode kerusakan terdeteksi")
        
        c.showPage()
        c.save()
        
        st.download_button(
            label="📥 Unduh Laporan PDF",
            data=buffer.getvalue(),
            file_name=f"laporan_diagnosa_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
            mime="application/pdf"
        )
        st.success("✅ Laporan PDF berhasil dibuat!")

# ========== TAB 4: PANDUAN ==========
with tab4:
    st.subheader("📖 Panduan Penggunaan")
    st.markdown("""
    ### 🔌 Koneksi ke Motor
    1. Pilih Port COM yang digunakan alat diagnosa di panel sebelah kiri
    2. Klik tombol **Hubungkan**
    3. Catatan: Protokol komunikasi ECU berbeda tiap merk motor, sesuaikan kode dengan alat yang kamu gunakan
    
    ### ▶ Memulai Pemantauan
    1. Buka tab **Dashboard & Grafik**
    2. Klik **Mulai Simulasi** untuk melihat perubahan data sensor
    3. Grafik akan menampilkan perubahan RPM, suhu, TPS, dan tekanan MAP secara realtime
    
    ### ⚠️ Membaca Kode Kerusakan
    1. Buka tab **Kode Kerusakan (DTC)**
    2. Klik **Baca Kode Kerusakan**
    3. Klik pada kode yang muncul untuk melihat panduan penanganan
    4. Setelah diperbaiki, klik **Hapus Kode Kerusakan** untuk mereset lampu indikator
    
    ### 💾 Menyimpan Hasil
    1. Buka tab **Laporan & Log**
    2. Pilih format CSV atau PDF
    3. Klik tombol unduh untuk menyimpan hasil pemeriksaan
    """)
    
    st.divider()
    st.subheader("📋 Kepanjangan Istilah Lengkap")
    st.table({
        "Singkatan": ["FI", "ECU", "DTC", "RPM", "MAP", "IAT", "TPS", "O2"],
        "Kepanjangan": [
            "Fuel Injection (Sistem Injeksi Bahan Bakar)",
            "Electronic Control Unit (Otak Mesin)",
            "Diagnostic Trouble Code (Kode Masalah Kerusakan)",
            "Rotation Per Minute (Putaran poros engkol per menit)",
            "Manifold Absolute Pressure (Sensor tekanan udara masuk)",
            "Intake Air Temperature (Sensor suhu udara masuk)",
            "Throttle Position Sensor (Sensor posisi katup gas)",
            "Oxygen Sensor (Sensor kadar oksigen di knalpot)"
        ]
    })

# Auto-refresh saat simulasi berjalan
if st.session_state.simulasi_aktif:
    time.sleep(0.8)
    st.rerun()
