# Rasa Nusantara

Platform edukasi kuliner Indonesia untuk wisatawan. Pengunjung bisa menjelajahi hidangan khas Nusantara: sejarah, bahan, profil rasa, tingkat pedas, dan asal daerahnya, dalam dua bahasa (Indonesia dan Inggris).

Dibangun dengan Python standar (`http.server`) tanpa framework web, dan MySQL sebagai sumber data menu (opsional).

## Fitur
 
- **Beranda**: dropdown *Kategori makanan* (nasi, mie, kuah, tanpa kuah, daging ayam, daging sapi), pilihan berdasarkan daerah, chip kategori kuliner, dan daftar hidangan terpopuler.
- **Menu**: daftar seluruh hidangan dengan filter dropdown yang sama di navbar.
- **Detail hidangan**: cerita, bahan utama, profil rasa, tingkat pedas, paduan rasa, dan "Bedah makanan" (klik komponen untuk melihat fungsinya).
- **Taste Matcher**: atur preferensi rasa (pedas, manis, gurih, kaya rasa, segar) dan pantangan, lalu dapatkan 3 rekomendasi teratas.
- **Tanya AI**: asisten chat tentang kuliner, alergen, dan tingkat pedas, memakai Groq API.
- **Suara kuesioner**: kartu menu menampilkan "Dipilih X dari Y responden" dari hasil survei.
- **Dua bahasa**: ganti ID/EN lewat navbar.

## Menjalankan

Butuh Python 3.10 atau lebih baru.

```bash
git clone <url-repo-anda>
cd <nama-folder-repo>
pip install mysql-connector-python
python main.py
```

Lalu buka http://localhost:8000.

> Pastikan terminal berada di folder yang berisi `main.py` sebelum menjalankan perintah di atas.

## Pengaturan (`.env`)

Semua pengaturan bersifat opsional. Buat file `.env` di folder yang sama dengan `main.py` (file ini tidak ikut git):

```env
GEMINI_API_KEY=isi_kunci_gemini_anda
GEMINI_MODEL=gemini-3.5-flash-lite
GROQ_API_KEY=isi_kunci_groq_anda
GROQ_MODEL=nama_model_groq
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=kuliner_nusantara
PORT=8000
```

| Variabel | Fungsi | Bawaan |
|---|---|---|
| `GEMINI_API_KEY` | Kunci API Gemini untuk fitur Tanya AI (diprioritaskan jika diatur). | kosong |
| `GEMINI_MODEL` | Model Gemini yang dipakai chat | `gemini-3.5-flash-lite` |
| `GROQ_API_KEY` | Kunci API Groq alternatif untuk fitur Tanya AI. Tanpa API key, chat menampilkan pesan bahwa kunci belum diatur. | kosong |
| `GROQ_MODEL` | Model Groq yang dipakai chat | ada di `helpers.py` |
| `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | Koneksi MySQL | `localhost`, `root`, kosong, `kuliner_nusantara` |
| `PORT` | Port server | `8000` |

Kalau MySQL tidak bisa dihubungi, menu otomatis dibaca dari `data.py`, jadi aplikasi tetap jalan tanpa database.

**Jangan pernah mengunggah kunci API ke GitHub.** `.env` sudah tercantum di `.gitignore`.

## Struktur proyek

```
.
├── main.py              server dan halaman beranda, menu, Taste Matcher
├── data.py              teks antarmuka dan menu cadangan
├── db.py                pembaca menu dari MySQL
├── dish_detail.py       halaman detail hidangan
├── navbar.py            navbar dan dropdown kategori makanan
├── website_layout.py    kerangka halaman, footer, widget Tanya AI
├── helpers.py           terjemahan, Taste Matcher, chatbot Groq
├── survey.py            penghitung suara kuesioner
├── survey_votes.csv     data jawaban kuesioner
├── env_loader.py        pembaca .env
├── templates/layout.css gaya halaman
└── static/images/       foto hidangan
```

## Mengelola data

**Menambah atau mengubah menu.** Isi menu ada di MySQL (tabel `dishes`, `dish_components`, `dish_tags`) atau, sebagai cadangan, di daftar `DISHES` pada `data.py`. Filter dropdown dan kartu daerah mengikuti data ini: kartu daerah dibentuk dari kolom `region`, dan dropdown mencocokkan kata kunci pada nama, bahan, dan komponen hidangan.

**Gambar menu.** Simpan di `static/images/<slug>.jpeg` (atau `.jpg`, `.png`, `.webp`). `slug` harus sama dengan yang ada di data menu.

**Suara kuesioner.** Ekspor hasil survei dari Google Sheets (File > Download > CSV) lalu timpa `survey_votes.csv`. Tidak perlu restart server. Kolom yang dipakai adalah yang judulnya memuat kata "terenak", dan jawabannya harus cocok dengan nama menu bahasa Indonesia (misalnya "ayam geprek"). Alias ejaan, seperti "bakso" menjadi "baso", diatur di `SPELLING_ALIASES` pada `survey.py`.

## Catatan

`REFACTOR_OVERVIEW.md` berisi catatan refactor kode yang dilakukan sebelumnya.
