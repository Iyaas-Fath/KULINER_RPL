# AI Overview: refactor KULINER_RPL

**Refactor** adalah merapikan struktur internal kode tanpa mengubah fungsi atau hasil akhirnya.
Pengguna tidak melihat perbedaan, tetapi kodenya lebih bersih dan mudah dirawat.
Di repo ini refactor dilakukan dalam tiga langkah terpisah, dan hasilnya diuji, bukan sekadar diklaim aman.

## Yang diubah

| Area | Sebelum | Sesudah |
|---|---|---|
| Modul tidak terpakai | `dish_card`, `dish_catalog`, `hero_section`, `search_bar`, `food_explorer` (tidak di-import dari `main.py`) | dihapus |
| Pemuat `.env` | dua fungsi hampir kembar di `db.py` dan `helpers.py` | satu fungsi di `env_loader.py` |
| CSS halaman | ~840 baris di dalam f-string `website_layout.py`, tiap kurung ditulis ganda `{{ }}` | `templates/layout.css` biasa; `website_layout.py` turun dari 967 ke 133 baris |
| Kode Python total | 2727 baris | 1781 baris |
| Komentar (`/antislop-code`) | catatan riwayat dan blok 9 baris di `data.py`, rujukan "Foto 2" | satu atau dua baris yang menjelaskan alasan; kode tidak disentuh |
| `.gitignore` | isi yang sama tertulis tiga kali | satu kali |

## Cara pembuktian
- 33 halaman (beranda, menu, Taste Matcher, tips, tiap detail dalam ID/EN, 404, file statis) disimpan sebelum dan sesudah refactor: **identik byte per byte**.
- Lima skenario `.env` (kosong, nilai sudah ada, nilai kosong, dan lainnya) menghasilkan `os.environ` yang sama pada kode lama dan baru.
- `pyflakes` bersih: tidak ada import atau variabel yang tidak terpakai.

## Yang sengaja tidak diubah
Logika Taste Matcher, chatbot Groq, pembacaan MySQL, dan teks di halaman. Satu-satunya perubahan perilaku adalah label rating di kartu menu (lihat bawah), dan itu dikerjakan setelah refactor selesai diuji.

## Perubahan fitur terpisah: rating dari kuesioner
Angka bintang tulisan tangan (4.7 / 4.8) diganti dengan jumlah suara "makanan terenak" dari `survey_votes.csv`, misalnya "Dipilih 4 dari 12 responden". Kuesionernya memilih satu favorit, bukan memberi nilai, jadi hitungan suara lebih jujur daripada mengubahnya menjadi skor bintang.
