# PemWisata — Aplikasi Layanan Pemandu Wisata Lokal

**Kelompok:** Mieayamjabrig (Kelas IF-48-08)  
**Mata Kuliah:** CAK3EAB3 — Komputasi Awan dan Terdistribusi  
**Institusi:** Program Studi S1 Informatika, Fakultas Informatika, Universitas Telkom (2026)

## Anggota Kelompok
* **Fauzan Ahmad Choiry** — 103012400120
* **Muh. Dava Razwa** — 103012400035
* **Putra Rizaqi Athallah** — 103012400022
* **A. Najwa Sabrina Nusawan** — 103012400180

---

## Deskripsi Proyek
**PemWisata** adalah aplikasi web yang menghubungkan wisatawan dengan pemandu wisata lokal untuk menelusuri profil pemandu, membandingkan tarif dan jadwal ketersediaan, serta melakukan reservasi secara daring. Komunikasi antara *front-end* dan *back-end* menggunakan **protokol HTTP** dengan penyimpanan data *in-memory* (tanpa database).

## Cara Menjalankan Aplikasi di Visual Studio Code
1. **Buka Folder di VS Code:**
2. **Jalankan Back-End (Server HTTP):**
* Buka terminal baru di VS Code
* **cd backend**
* **python -m pip install flask flask-cors**
* **python app.py**
3. **buka browser:**
ketik:(http://localhost:5000)

### Struktur File Proyek
```text
tugasawan/
├── app.py              # Server Back-End (Python Flask HTTP API & Static Server)
├── login.html          # Halaman Masuk & Pendaftaran Pengguna
├── dashboard.html      # Halaman Menu Utama (Dashboard, Data Pemandu, Laporan Reservasi, Pengaturan)
└── README.md           # Dokumentasi & Panduan Menjalankan Aplikasi
