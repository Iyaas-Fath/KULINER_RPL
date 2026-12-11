"""Teks antarmuka dan data hidangan (FR1, FR2, FR3, FR4)."""

# Teks dua bahasa disusun sebagai pasangan (id, en).
UI = {
    "home": ("Beranda", "Home"),
    "menu": ("Menu", "Menu"),
    "ph": ("Cari menu, bahan, atau daerah...", "Search dish, ingredient, or region..."),
    "btn": ("Temukan", "Search"),
    "title": ("Nikmati Kekayaan Rasa Nusantara", "Discover the Rich Flavors of Indonesia"),
    "sub": (
        "Jelajahi kuliner tradisional Indonesia: sejarah, bahan, dan profil rasanya.",
        "Explore traditional Indonesian cuisine: history, ingredients, and flavor profile.",
    ),
    "reg": ("Pilihan Berdasarkan Daerah", "Regional Picks"),
    "cat": ("Kategori Kuliner", "Culinary Categories"),
    # Kategori hanya yang masih punya menu (Soto, Jajanan, dan Katalog Opsional sudah dihapus).
    "cats": (
        ["Semua", "Nasi & Mie", "Sup & Kuah", "Sate"],
        ["All", "Rice & Noodles", "Soups & Broths", "Satay"],
    ),
    "pop": ("Hidangan Terpopuler", "Most Popular Dishes"),
    "detail": ("Lihat detail", "View details"),
    "ingr": ("Bahan utama", "Main ingredients"),
    "flavor": ("Profil rasa", "Flavor profile"),
    "spice": ("Tingkat pedas", "Spice level"),
    "pair": ("Paduan rasa", "Flavor pairing"),
    "bedah": ("Bedah makanan", "Inside the dish"),
    "bedah_sub": (
        "Klik komponen untuk melihat penjelasan bahan dan fungsinya.",
        "Click a component to see what it is and why it matters.",
    ),
    "hint": ("Pilih salah satu bahan di atas.", "Pick an ingredient above."),
    "back": ("Kembali ke beranda", "Back to home"),
    "other": ("Rekomendasi menu lainnya", "More dishes to try"),
    "none": ("Tidak ada hidangan yang cocok.", "No matching dishes found."),
    "foot": (
        "Platform edukasi kuliner untuk wisatawan.",
        "A culinary education platform for visitors.",
    ),
}

# Daftar menu dibuat SAMA dengan gambar di folder static/images/.
# Nilai "slug" harus persis sama dengan nama file gambar (tanpa ekstensi), contoh:
#   slug "ayam-geprek"  ->  static/images/ayam-geprek.jpeg
# Kalau menu baru ditambahkan, taruh gambarnya dengan nama slug yang sama.
#
# "scores" (0-5) dipakai untuk label tingkat pedas dan Taste Matcher:
#   spicy = pedas, sweet = manis, savory = gurih, rich = kental, fresh = segar
# "dietary_tags" dipakai untuk info alergen dan filter pantangan:
#   contains_peanut, contains_coconut_milk, contains_beef
DISHES = [
    {
        "slug": "ayam-geprek",
        "name": ("Ayam Geprek", "Smashed Crispy Chicken"),
        "rating": "4.8",
        "region": ("Yogyakarta", "Yogyakarta"),
        "category": ("Nasi & Mie", "Rice & Noodles"),
        "story": (
            "Ayam goreng tepung renyah yang diulek (digeprek) bersama sambal bawang mentah pedas di atas cobek, lahir dari kreativitas kuliner mahasiswa di Yogyakarta dan kini digemari di seluruh Indonesia.",
            "Crispy battered fried chicken smashed (geprek) together with fiery raw garlic chili sambal on a stone mortar, born from student culinary creativity in Yogyakarta and now loved across Indonesia.",
        ),
        "ingr": (
            ["Daging ayam", "Tepung bumbu", "Cabai rawit", "Bawang putih", "Minyak panas"],
            ["Chicken", "Seasoned batter flour", "Bird's-eye chili", "Garlic", "Hot oil"],
        ),
        "flavor": (
            "Gurih renyah, pedas menyengat, aroma bawang putih kuat",
            "Crispy and savory, intensely spicy, with a strong garlic aroma",
        ),
        "spice": ("Tinggi (bisa disesuaikan jumlah cabai)", "High (adjustable by chili amount)"),
        "pair": (
            "Nasi putih hangat, lalapan timun-kol, tempe/tahu goreng, es teh manis",
            "Warm steamed rice, fresh cucumber and cabbage, fried tempeh or tofu, sweet iced tea",
        ),
        "scores": {"spicy": 5, "sweet": 0, "savory": 4, "rich": 3, "fresh": 1},
        "dietary_tags": [],
        "parts": [
            (
                ("Ayam Goreng Tepung Renyah", "Crispy Battered Chicken"),
                (
                    "Memberi tekstur garing di luar dan juicy di dalam sebagai sumber protein utama.",
                    "Provides a crunchy coating and juicy meat as the main protein.",
                ),
            ),
            (
                ("Sambal Bawang Geprek", "Smashed Garlic Sambal"),
                (
                    "Cabai rawit dan bawang putih mentah yang diulek dengan siraman minyak panas memberi rasa pedas menyengat dan aroma bawang putih yang kuat.",
                    "Raw bird's-eye chili and garlic crushed with a splash of hot oil deliver sharp heat and bold garlic aroma.",
                ),
            ),
        ],
    },
    {
        "slug": "nasi-goreng-maut",
        "name": ("Nasgor Mawut", "Mawut Fried Rice & Noodles"),
        "rating": "4.8",
        "region": ("Jawa Tengah / Jawa Timur (Warung Burjo / Street Food)", "Central Java / East Java (Warung Burjo / Street Food)"),
        "category": ("Nasi & Mie", "Rice & Noodles"),
        "story": (
            "Perpaduan nasi goreng dan mi goreng yang dimasak bersamaan (mawut berarti campur/acak) dengan cita rasa gurih-manis dan aroma wajan yang kuat.",
            "A combination of fried rice and fried noodles stir-fried together (mawut means mixed or jumbled) featuring a savory-sweet flavor and strong wok aroma.",
        ),
        "ingr": (
            ["Nasi putih", "Mi telur", "Telur", "Sawi/kol", "Kecap manis", "Bawang putih"],
            ["Steamed white rice", "Egg noodles", "Egg", "Mustard greens/cabbage", "Sweet soy sauce", "Garlic"],
        ),
        "flavor": (
            "Gurih-manis, smoky wajan, tekstur campuran nasi dan mi",
            "Savory-sweet, smoky wok char, with a mixed texture of rice and noodles",
        ),
        "spice": ("Sedang–Tinggi", "Medium–High"),
        "pair": (
            "Acar timun-wortel, kerupuk, bawang goreng, telur ceplok/dadar",
            "Cucumber-carrot pickles, crispy crackers, fried shallots, sunny-side up or omelette egg",
        ),
        "scores": {"spicy": 4, "sweet": 3, "savory": 5, "rich": 3, "fresh": 1},
        "dietary_tags": [],
        "parts": [
            (
                ("Campuran Nasi & Mi Telur", "Mixed Rice & Egg Noodles"),
                (
                    "Perpaduan nasi dan mi yang dimasak bersama menyerap kecap manis dan bumbu bawang dengan aroma wajan yang kuat.",
                    "Rice and egg noodles stir-fried together absorb sweet soy sauce and garlic seasoning with rich wok aroma.",
                ),
            ),
            (
                ("Telur, Sayuran & Pelengkap", "Egg, Vegetables & Toppings"),
                (
                    "Sawi, kol, dan telur menambah tekstur serta keseimbangan rasa bersama acar dan kerupuk.",
                    "Mustard greens, cabbage, and egg add texture and balance alongside pickles and crackers.",
                ),
            ),
        ],
    },
    {
        "slug": "sate-taichan",
        "name": ("Sate Taichan dan Lontong", "Taichan Satay with Rice Cake"),
        "rating": "4.7",
        "region": ("Jakarta (Kurban / Modern Street Food)", "Jakarta (Senayan / Modern Street Food)"),
        "category": ("Sate", "Satay"),
        "story": (
            "Varian sate modern dengan daging ayam yang dibakar tanpa bumbu kacang maupun kecap manis, ditonjolkan oleh rasa asin gurih, perasan jeruk nipis, dan sambal pedas.",
            "A modern satay variation featuring grilled chicken skewers cooked without peanut sauce or sweet soy sauce, highlighted by savory saltiness, fresh lime juice, and fiery chili sambal.",
        ),
        "ingr": (
            ["Daging ayam", "Bawang putih", "Garam", "Kaldu bubuk", "Cabai rawit", "Jeruk nipis"],
            ["Chicken meat", "Garlic", "Salt", "Bouillon powder", "Bird's-eye chili", "Key lime"],
        ),
        "flavor": (
            "Gurih asin, segar asam jeruk, pedas menyengat",
            "Savory and salty, zesty citrus tang, intensely spicy",
        ),
        "spice": ("Tinggi", "High"),
        "pair": (
            "Lontong, sambal taichan, jeruk nipis",
            "Compressed rice cake (lontong), taichan chili sambal, fresh lime",
        ),
        "scores": {"spicy": 5, "sweet": 0, "savory": 4, "rich": 1, "fresh": 4},
        "dietary_tags": [],
        "parts": [
            (
                ("Ayam Bakar Bumbu Bawang & Garam", "Garlic & Salt Grilled Chicken"),
                (
                    "Daging ayam dimarinasi bawang putih, garam, dan kaldu bubuk tanpa kecap sehingga gurih asinnya menonjol.",
                    "Chicken marinated with garlic, salt, and bouillon without sweet soy sauce so its clean savory flavor stands out.",
                ),
            ),
            (
                ("Sambal Taichan & Jeruk Nipis", "Taichan Sambal & Lime"),
                (
                    "Sambal cabai rawit pedas menyengat berpadu perasan jeruk nipis segar dan potongan lontong.",
                    "Fiery bird's-eye chili sambal pairs with fresh lime juice and sliced compressed rice cake.",
                ),
            ),
        ],
    },
    {
        "slug": "sate-madura-nasi",
        "name": ("Sate Madura dan Nasi", "Madura Satay with Rice"),
        "rating": "4.8",
        "region": ("Madura (Jawa Timur)", "Madura (East Java)"),
        "category": ("Sate", "Satay"),
        "story": (
            "Tusukan daging panggang yang disiram bumbu kacang kental beraroma bawang dan kecap manis, khas tradisi kuliner Pulau Madura.",
            "Grilled meat skewers generously coated in rich peanut sauce fragrant with garlic and sweet soy sauce, rooted in the culinary tradition of Madura Island.",
        ),
        "ingr": (
            ["Daging ayam/kambing", "Kacang tanah", "Kecap manis", "Bawang putih", "Kemiri"],
            ["Chicken or lamb meat", "Peanuts", "Sweet soy sauce", "Garlic", "Candlenut"],
        ),
        "flavor": (
            "Gurih kacang, manis legit, smoky hasil bakaran",
            "Savory peanut richness, deep caramel sweetness, smoky charcoal-grilled notes",
        ),
        "spice": ("Menyesuaikan sambal/cabai (Rendah–Sedang)", "Adjustable with chili sambal (Low–Medium)"),
        "pair": (
            "Nasi putih atau lontong, irisan bawang merah, jeruk limau",
            "Steamed white rice or compressed rice cake, sliced shallots, kaffir lime",
        ),
        "scores": {"spicy": 2, "sweet": 4, "savory": 4, "rich": 4, "fresh": 1},
        "dietary_tags": ["contains_peanut"],
        "parts": [
            (
                ("Tusukan Daging Panggang & Bumbu Kacang", "Grilled Skewers & Peanut Sauce"),
                (
                    "Daging panggang beraroma smoky disiram bumbu kacang halus dengan kemiri, bawang putih, dan kecap manis.",
                    "Smoky grilled meat coated in smooth peanut sauce blended with candlenut, garlic, and sweet soy sauce.",
                ),
            ),
            (
                ("Nasi Putih, Bawang Merah & Jeruk Limau", "Steamed Rice, Shallots & Lime"),
                (
                    "Nasi putih, irisan bawang merah segar, dan perasan jeruk limau menyeimbangkan rasa manis-gurih bumbu kacang.",
                    "Steamed rice, fresh sliced shallots, and squeezed lime balance the rich sweet-savory peanut sauce.",
                ),
            ),
        ],
    },
    {
        "slug": "pecel-lele-sambal-hijau",
        "name": ("Pecel Lele dan Nasi", "Fried Catfish with Rice & Sambal"),
        "rating": "4.7",
        "region": ("Lamongan / Jawa Timur", "Lamongan / East Java"),
        "category": ("Nasi & Mie", "Rice & Noodles"),
        "story": (
            "Ikan lele goreng renyah yang disajikan bersama sambal terasi segar dan lalapan, menjadi salah satu ikon kuliner malam paling populer di Indonesia.",
            "Crispy fried catfish served with fresh shrimp-paste sambal and raw vegetables, standing as one of Indonesia's most iconic late-night street foods.",
        ),
        "ingr": (
            ["Ikan lele", "Cabai", "Tomat", "Terasi", "Timun", "Kemangi"],
            ["Catfish", "Chili", "Tomato", "Shrimp paste (terasi)", "Cucumber", "Lemon basil"],
        ),
        "flavor": (
            "Gurih renyah, pedas segar, aromatik daun kemangi",
            "Crispy and savory, fresh spicy heat, aromatic lemon basil notes",
        ),
        "spice": ("Sedang–Tinggi", "Medium–High"),
        "pair": (
            "Nasi putih hangat, kol goreng, tempe/tahu goreng",
            "Warm steamed white rice, fried cabbage, fried tempeh or tofu",
        ),
        "scores": {"spicy": 4, "sweet": 1, "savory": 4, "rich": 2, "fresh": 3},
        "dietary_tags": [],
        "parts": [
            (
                ("Ikan Lele Goreng Renyah", "Crispy Fried Catfish"),
                (
                    "Ikan lele berbumbu digoreng kering hingga kulitnya renyah dan daging bagian dalamnya tetap lembut.",
                    "Seasoned catfish deep-fried until the skin is crisp while the inside stays tender.",
                ),
            ),
            (
                ("Sambal Terasi & Lalapan Kemangi", "Shrimp-Paste Sambal & Fresh Herbs"),
                (
                    "Perpaduan cabai, tomat, dan terasi menghadirkan pedas segar yang dilengkapi timun serta daun kemangi aromatik.",
                    "A blend of chili, tomato, and shrimp paste brings bright heat paired with crisp cucumber and fragrant lemon basil.",
                ),
            ),
        ],
    },
    {
        "slug": "bakso-malang",
        "name": ("Baso Malang", "Malang Meatball Soup"),
        "rating": "4.8",
        "region": ("Malang (Jawa Timur)", "Malang (East Java)"),
        "category": ("Sup & Kuah", "Soups & Broths"),
        "story": (
            "Sajian bakso berkuah kaldu bening dengan isian beragam yang mencerminkan kekayaan street food khas Malang.",
            "A clear beef broth meatball soup packed with varied savory fillings that reflects the rich street-food culture of Malang.",
        ),
        "ingr": (
            ["Daging sapi", "Tepung tapioka", "Tahu isi", "Pangsit", "Kaldu sapi"],
            ["Beef", "Tapioca flour", "Stuffed tofu", "Wontons", "Beef broth"],
        ),
        "flavor": (
            "Gurih kaldu, daging kenyal, hangat",
            "Savory clear broth, bouncy beef meatballs, comforting warmth",
        ),
        "spice": ("Menyesuaikan sambal (Rendah–Tinggi)", "Adjustable with chili sambal (Low–High)"),
        "pair": (
            "Lontong atau mi kuning, bawang goreng, seledri, jeruk limau",
            "Compressed rice cake or yellow noodles, fried shallots, celery, kaffir lime",
        ),
        "scores": {"spicy": 3, "sweet": 1, "savory": 5, "rich": 3, "fresh": 2},
        "dietary_tags": ["contains_beef"],
        "parts": [
            (
                ("Kuah Kaldu Sapi Bening", "Clear Beef Broth"),
                (
                    "Kaldu sapi hangat yang gurih menyatukan bakso dan seluruh isian dalam satu mangkuk.",
                    "Warm, savory clear beef broth brings together the meatballs and assorted fillings in one bowl.",
                ),
            ),
            (
                ("Bakso Sapi, Tahu Isi & Pangsit", "Beef Meatballs, Stuffed Tofu & Wontons"),
                (
                    "Kombinasi daging sapi kenyal, tahu isi lembut, dan pangsit memberikan kontras tekstur di setiap suapan.",
                    "A mix of bouncy beef meatballs, soft stuffed tofu, and wontons adds textural contrast to every bite.",
                ),
            ),
        ],
    },
    {
        "slug": "mie-ayam-wonogiri",
        "name": ("Mie Ayam Wonogiri", "Wonogiri Chicken Noodles"),
        "rating": "4.8",
        "region": ("Wonogiri (Jawa Tengah)", "Wonogiri (Central Java)"),
        "category": ("Nasi & Mie", "Rice & Noodles"),
        "story": (
            "Hidangan mi gandum kenyal dengan topping ayam suwir berbumbu gurih-manis khas tradisi kuliner Wonogiri yang akrab di berbagai daerah.",
            "Springy wheat noodles topped with savory-sweet seasoned shredded chicken rooted in Wonogiri's culinary tradition and beloved across many regions.",
        ),
        "ingr": (
            ["Mi kuning/gandum", "Daging ayam", "Sawi hijau", "Daun bawang", "Bawang goreng"],
            ["Yellow wheat noodles", "Chicken meat", "Mustard greens", "Scallions", "Fried shallots"],
        ),
        "flavor": (
            "Gurih, sedikit manis, aroma rempah ringan",
            "Savory, mildly sweet, with a gentle aromatic spice note",
        ),
        "spice": ("Menyesuaikan sambal (Rendah–Sedang)", "Adjustable with chili sambal (Low–Medium)"),
        "pair": (
            "Kuah kaldu terpisah, pangsit goreng, kerupuk, acar",
            "Separate clear broth, crispy fried wontons, crackers, pickled vegetables",
        ),
        "scores": {"spicy": 2, "sweet": 3, "savory": 4, "rich": 3, "fresh": 2},
        "dietary_tags": [],
        "parts": [
            (
                ("Mi Gandum Kenyal & Ayam Suwir Gurih-Manis", "Springy Wheat Noodles & Savory-Sweet Chicken"),
                (
                    "Mi kuning kenyal berpadu topping ayam suwir berbumbu rempah gurih-manis khas Wonogiri.",
                    "Springy yellow wheat noodles paired with Wonogiri-style savory-sweet spiced shredded chicken.",
                ),
            ),
            (
                ("Sawi Hijau, Daun Bawang & Kuah Terpisah", "Mustard Greens, Scallions & Separate Broth"),
                (
                    "Sawi hijau, daun bawang, bawang goreng, serta kuah kaldu terpisah melengkapi rasa dan kesegaran hidangan.",
                    "Mustard greens, scallions, fried shallots, and separate broth round out the flavor and freshness.",
                ),
            ),
        ],
    },
]