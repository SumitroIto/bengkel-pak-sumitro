# 🛵 Aplikasi Diagnosa Bengkel Pak Sumitro
### SMK Azzahra Sepatan

Aplikasi AI untuk diagnosa kelistrikan sepeda motor, dibuat dari NOL oleh Pak Sumitro, Guru Kelistrikan Sepeda Motor SMK Azzahra Sepatan.

Aplikasi ini bisa dibuka di HP siapa saja lewat link:
**https://s.id/ayecE**

---

## 🎯 Apa Fungsi Aplikasi Ini?

Anak-anak SMK / montir tinggal isi hasil pengukuran motor:
- Voltase Aki
- Tegangan Busi
- Lampu (Terang / Redup)
- Klakson (Nyaring / Pelan)
- Starter (Gampang / Susah)

Terus pencet tombol **CEK MOTOR**, langsung keluar hasilnya:
- **Bagus** = Motor aman, bisa langsung jalan
- **Perlu Servis** = Mesin bagus, tapi cek kabel lampu / klakson
- **Soak** = Aki sudah soak, sebaiknya ganti aki

---

## 📚 Perjalanan Belajar - Dari NOL Sampai Deploy

### Minggu 1 - Dasar Python
- **Hari 1-5:** Kenalan Python, print, variabel, tipe data
- **Hari 6:** Bikin fungsi kasir `hitung_total()`
- **Hari 7:** If-Else, perulangan

### Minggu 2 - Data & AI Warung
- **Hari 8:** Baca data pakai Pandas
- **Hari 9:** Bikin grafik pakai Matplotlib
- **Hari 10:** AI nebak angka (omzet) pakai LinearRegression
- **Hari 11:** AI nebak angka dari 2 hal (bakso + es teh)
- **Hari 12:** AI nebak kategori (laris / sepi) pakai DecisionTreeClassifier
- **Hari 13:** Gabung semua jadi 1 aplikasi `Warung.py`
- **Hari 14:** Pindah dari Warung ke Bengkel

### Bab Kelistrikan - Aplikasi Bengkel Beneran
- **Tahap 1:** Data aki beneran (12.5 - 12.8 volt = bagus, di bawah 11.5 = soak)
- **Tahap 2:** Diagnosa dari 5 hal (aki, busi, lampu, klakson, starter)
- **Tahap 3:** Hasil jadi 3 kategori (bagus / perlu servis / soak)
- **Tahap 4:** Aplikasi bisa ditanya pakai `input()`
- **Tahap 5:** Bisa cek motor berkali-kali pakai `while True`
- **Tahap 6:** Hasilnya kesimpan otomatis jadi `laporan_bengkel.csv`

### Tahap 7 - Jadi Aplikasi Web
- **Tahap 7:** Kasih tombol pakai Streamlit (`st.title`, `st.number_input`, `st.button`)
- **Tahap 8:** Ganti warna background pakai CSS
- **Tahap 9:** Ganti judul jadi SMK Azzahra Sepatan
- **Tahap 10:** Pasang logo sekolah
- **Tahap 11:** Deploy ke internet

---

## 🗂️ Isi Folder

```
bengkel-pak-sumitro /
   - Motor.py            -> Kode utama aplikasi
   - requirements.txt    -> Daftar bahan (streamlit, pandas, scikit-learn)
   - logo.png            -> Logo SMK Azzahra Sepatan (opsional)
   - README.md           -> File ini
```

---

## ⚙️ Cara Jalanin di Laptop (Localhost)

1. Install bahan-bahannya:
```
pip install streamlit pandas scikit-learn
```

2. Jalanin aplikasinya:
```
cd C:\bengkel-pak-sumitro
streamlit run Motor.py
```

3. Buka di browser:
```
http://localhost:8501
```

---

## 🌐 Cara Deploy ke Internet (Biar Bisa Dibuka di HP)

1. Upload `Motor.py` dan `requirements.txt` ke GitHub, repo `bengkel-pak-sumitro`
2. Buka `share.streamlit.io`, login pakai GitHub
3. Buat aplikasi baru, pilih repo `bengkel-pak-sumitro`, file `Motor.py`
4. Pencet Deploy, tunggu 2-3 menit
5. Dapat link, misal `https://bengkel-pak-sumitro.streamlit.app`
6. Pendekin link-nya di `s.id` jadi `s.id/ayecE`

---

## 🧠 Konsep AI Yang Dipakai

- **LinearRegression:** Buat nebak angka (omzet / biaya servis)
- **DecisionTreeClassifier:** Buat nebak kategori (bagus / perlu servis / soak)
- **Pelajaran penting:** AI cuma sepintar datanya. Kalau data salah 1 angka, tebakannya ikut salah. Sama kayak kelistrikan motor, kalau 1 kabel salah pasang, motornya tidak hidup.

---

## 👨‍🏫 Tentang Pembuat

**Pak Sumitro**
Guru Kelistrikan Sepeda Motor, SMK Azzahra Sepatan.
Belajar Python & AI dari NOL, sambil mengajar, untuk bekal pensiun.
3 tahun lagi pensiun, tapi sudah menyiapkan bekal baru: Guru Kelistrikan Motor + Bisa AI.

> "Banyak orang pensiun terus bingung mau ngapain. Saya menyiapkan dari 3 tahun sebelumnya."

---

## 📞 Cara Edit / Menyempurnakan

1. Edit `Motor.py` di Sublime Text
2. Save (Ctrl + S)
3. Coba dulu di localhost
4. Kalau sudah cocok, upload lagi ke GitHub
5. Tunggu 2 menit, refresh di HP, otomatis berubah

---

Dibuat dengan semangat belajar dari NOL. Semoga bermanfaat untuk anak-anak SMK Azzahra Sepatan.
