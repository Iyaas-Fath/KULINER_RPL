# Bedah Kuliner Nusantara

Website lokal Flask untuk eksplorasi makanan khas Indonesia.

## Menjalankan

Buka folder project ini di VS Code, lalu buka Terminal.

```powershell
python -m pip install -r requirements.txt
python app.py
```

Kemudian buka:

```text
http://localhost:5000
```

atau:

```text
http://127.0.0.1:5000
```

## Struktur

```text
Bedah_Kuliner_Nusantara/
├── app.py
├── data.json
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── css/
        └── style.css
```

## Fitur

- Homepage modern
- Explore makanan Nusantara
- Search dan filter daerah/kategori
- Detail makanan
- Ingredients
- Taste profile
- Cultural story
- Export JSON
- Import JSON
- Data utama tersimpan lokal di `data.json`
- Tidak menggunakan database/cloud

## Catatan

Gambar demo saat ini memakai URL gambar dari Unsplash, sehingga gambar membutuhkan internet. Fungsi utama aplikasi, data JSON, search, filter, detail, export, dan import tetap berjalan melalui server lokal.

## Gambar
Gambar Rawon, Gudeg, Rendang, Pempek, Soto Betawi, dan Coto Makassar menggunakan gambar yang diberikan, diproses ulang ke ukuran web HD (lebar 1600px), lalu disimpan lokal di `static/images/`.


## Akses dari HP dengan Wi-Fi berbeda

Website tetap berjalan di laptop, tetapi bisa dibagikan ke HP melalui internet menggunakan ngrok.

### 1. Jalankan Flask

```powershell
python app.py
```

### 2. Install dan login ngrok

Install ngrok dari situs resmi:
https://ngrok.com/download

Setelah login, jalankan:

```powershell
ngrok config add-authtoken "TOKEN_KAMU"
```

### 3. Buat URL publik

Buka terminal baru dan jalankan:

```powershell
ngrok http 5000
```

Ngrok akan menampilkan URL seperti:

```text
https://contoh-123.ngrok.app
```

Buka URL tersebut di HP. HP boleh menggunakan Wi-Fi atau jaringan seluler yang berbeda dari laptop.

### Catatan

- Terminal `python app.py` harus tetap berjalan.
- Terminal `ngrok http 5000` juga harus tetap berjalan.
- Menutup ngrok akan menghentikan URL publik.
- Untuk penggunaan lokal saja, cukup buka `http://localhost:5000`.
