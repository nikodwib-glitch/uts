# Niko Dwi Bekti — Personal Portfolio

Website portofolio pribadi berbasis Django yang digunakan untuk menampilkan informasi profil, pendidikan, keterampilan, proyek, pengalaman, dan informasi kontak.

Website ini dilengkapi Dashboard Admin untuk mengelola data portofolio melalui fitur CRUD (Create, Read, Update, Delete).

## Identitas Pengembang

- **Nama:** Niko Dwi Bekti
- **NIM:** 251111063
- **Kelas:** Informatika B
- **Program Studi:** Informatika

## Teknologi yang Digunakan

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite (database lokal)
- PostgreSQL (database produksi)
- Vercel (deployment)

## Fitur Utama

1. **Home** — Menampilkan profil singkat dan foto.
2. **About** — Menampilkan informasi tentang pengembang.
3. **Projects** — Menampilkan daftar proyek.
4. **Skills** — Menampilkan keterampilan yang dimiliki.
5. **Education** — Menampilkan riwayat pendidikan.
6. **Experience** — Menampilkan pengalaman.
7. **Contact** — Menyediakan informasi kontak.
8. **Dashboard Admin** — Mengelola data portofolio melalui fitur CRUD.
9. **Responsive Design** — Tampilan menyesuaikan ukuran layar perangkat.

## Cara Menjalankan Secara Lokal

1. Clone repository:

   ```bash
   git clone https://github.com/nikodwib-glitch/uts.git
   ```

2. Masuk ke folder proyek:

   ```bash
   cd uts
   ```

3. Buat virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Aktifkan virtual environment di Windows:

   ```bash
   .venv\Scripts\activate
   ```

5. Instal dependensi:

   ```bash
   pip install -r requirements.txt
   ```

6. Jalankan migrasi database:

   ```bash
   python manage.py migrate
   ```

7. Jalankan server:

   ```bash
   python manage.py runserver
   ```

8. Buka website melalui:

   `http://127.0.0.1:8000/`

## Deployment

Website telah di-deploy menggunakan Vercel dan menggunakan PostgreSQL untuk database produksi.

**Website:** https://uts-olive-gamma.vercel.app/

**GitHub Repository:** https://github.com/nikodwib-glitch/uts

## Tujuan Proyek

Proyek ini dibuat untuk memenuhi tugas UTS mata kuliah yang berkaitan dengan pengembangan aplikasi web, sekaligus menerapkan pengelolaan data menggunakan Django dan database.