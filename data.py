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
    "cats": (
        ["Semua", "Nasi & Mie", "Soto", "Sup & Kuah", "Sate", "Jajanan & Camilan", "Katalog Opsional"],
        ["All", "Rice & Noodles", "Soto", "Soups & Broths", "Satay", "Snacks & Street Food", "Optional Dish"],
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

DISHES = [
    {
        "slug": "nasgor",
        "name": ("Nasi Goreng Kampung", "Kampung Fried Rice"),
        "rating": "4.8",
        "region": ("Nusantara", "Indonesia"),
        "category": ("Nasi & Mie", "Rice & Noodles"),
        "story": (
            "Hidangan klasik rumahan dan kaki lima yang memanfaatkan nasi pera dengan bumbu bawang, cabai, kecap, dan aroma wajan panas.",
            "A classic home and street-food staple turning day-old rice into a fragrant dish with shallots, chili, sweet soy sauce, and wok smoke.",
        ),
        "ingr": (
            ["Nasi putih pera", "Bawang merah & putih", "Cabai", "Kecap manis", "Telur"],
            ["Day-old rice", "Shallots & garlic", "Chili", "Sweet soy sauce", "Egg"],
        ),
        "flavor": (
            "Gurih, smoky, sedikit pedas terasi dan bawang",
            "Savory, smoky, mildly spicy with shrimp paste and shallots",
        ),
        "spice": ("Sedang", "Medium"),
        "pair": ("Acar timun, kerupuk, telur ceplok", "Cucumber pickles, crackers, fried egg"),
        "parts": [
            (
                ("Nasi Pera & Bumbu Tumis", "Day-Old Rice & Stir-Fry Paste"),
                (
                    "Menyerap bumbu bawang, terasi, dan kecap tanpa menggumpal saat dimasak api besar.",
                    "Absorbs shallots, shrimp paste, and sweet soy sauce without clumping over high heat.",
                ),
            ),
            (
                ("Telur Ceplok & Acar Timun", "Fried Egg & Cucumber Pickles"),
                (
                    "Menambah tekstur lembut dan rasa asam segar penyeimbang aroma smoky.",
                    "Adds richness and crisp acidity to balance the smoky wok flavor.",
                ),
            ),
        ],
    },
    {
        "slug": "mieayam",
        "name": ("Mie Ayam Bakso", "Chicken Noodle with Meatballs"),
        "rating": "4.8",
        "region": ("Jawa", "Java"),
        "category": ("Nasi & Mie", "Rice & Noodles"),
        "story": (
            "Populer di berbagai kota di Indonesia dengan topping ayam cincang berbumbu kecap-rempah serta kuah kaldu terpisah.",
            "Popular across Indonesian cities, featuring savory-sweet spiced minced chicken served with greens and warm broth.",
        ),
        "ingr": (
            ["Mie telur", "Ayam cincang", "Kecap manis", "Sawi hijau", "Bakso"],
            ["Egg noodles", "Minced chicken", "Sweet soy sauce", "Mustard greens", "Meatballs"],
        ),
        "flavor": (
            "Gurih manis rempah ayam, kuah kaldu hangat",
            "Savory-sweet spiced chicken with warm broth",
        ),
        "spice": ("Ringan", "Mild"),
        "pair": ("Pangsit goreng, sawi hijau, sambal rawit", "Fried wonton, mustard greens, chili sauce"),
        "parts": [
            (
                ("Mie Telur Kenyal & Minyak Ayam", "Chewy Egg Noodles & Chicken Oil"),
                (
                    "Dasar karbohidrat kenyal yang dilapisi minyak bawang gurih agar tidak lengket.",
                    "Springy noodle base coated in aromatic garlic-chicken oil for richness.",
                ),
            ),
            (
                ("Ayam Cincang Kecap & Sawi", "Soy-Braised Minced Chicken & Greens"),
                (
                    "Memberi rasa manis-gurih rempah dan kesegaran sayuran hijau.",
                    "Delivers sweet-savory spiced protein alongside crisp leafy greens.",
                ),
            ),
        ],
    },
    {
        "slug": "martabak",
        "name": ("Martabak Manis & Telur", "Sweet & Savory Stuffed Martabak"),
        "rating": "4.7",
        "region": ("Bangka / Nusantara", "Bangka / Indonesia"),
        "category": ("Jajanan & Camilan", "Snacks & Street Food"),
        "story": (
            "Jajanan malam legendaris yang hadir dalam dua karakter kontras: adonan tebal bersarang yang manis dan kulit tipis berisi telur serta daging.",
            "A legendary evening street snack with two distinct styles: thick airy sweet pancakes and crispy savory egg-filled pockets.",
        ),
        "ingr": (
            ["Tepung terigu", "Telur", "Cokelat & keju", "Daun bawang", "Bumbu kari"],
            ["Wheat flour", "Egg", "Chocolate & cheese", "Scallions", "Curry spice"],
        ),
        "flavor": (
            "Manis legit cokelat-keju dan gurih telur berbumbu",
            "Rich sweet chocolate-cheese and savory spiced egg",
        ),
        "spice": ("Ringan", "Mild"),
        "pair": ("Teh hangat, acar bawang (untuk martabak telur)", "Warm tea, pickled shallots (for savory martabak)"),
        "parts": [
            (
                ("Adonan Bersarang / Kulit Renyah", "Honeycomb Batter / Crispy Wrapper"),
                (
                    "Menentukan karakter tekstur lembut tebal pada martabak manis atau garing pada martabak telur.",
                    "Defines the fluffy honeycomb crumb in sweet martabak or crisp shell in savory martabak.",
                ),
            ),
            (
                ("Isian Cokelat-Keju / Telur Rempah", "Sweet Topping / Spiced Egg Filling"),
                (
                    "Memberikan kekayaan rasa manis gurih atau gurih berempah yang mengenyangkan.",
                    "Delivers rich sweet-savory or spiced savory satisfaction.",
                ),
            ),
        ],
    },
    {
        "slug": "soto-ayam-lamongan",
        "name": ("Soto Ayam Lamongan", "Lamongan Chicken Soto"),
        "rating": "4.8",
        "region": ("Jawa Timur", "East Java"),
        "category": ("Soto", "Soto"),
        "story": (
            "Varian soto berkuah kuning segar yang identik dengan taburan bubuk koya gurih dari campuran kerupuk udang dan bawang putih goreng.",
            "A fresh turmeric-scented soto variety known for savory koya powder made from fried shrimp crackers and garlic.",
        ),
        "ingr": (
            ["Ayam suwir", "Kuah kuning kunyit", "Bubuk koya", "Soun", "Jeruk nipis"],
            ["Shredded chicken", "Turmeric broth", "Koya powder", "Glass noodles", "Lime"],
        ),
        "flavor": (
            "Gurih kuning kunyit, segar jeruk nipis, kaya koya",
            "Savory turmeric-yellow broth, fresh lime, nutty koya",
        ),
        "spice": ("Sedang", "Medium"),
        "pair": ("Lontong, perkedel, sambal, jeruk nipis", "Compressed rice cake, potato fritter, chili paste, lime"),
        "parts": [
            (
                ("Kuah Kuning & Bubuk Koya", "Turmeric Broth & Koya Powder"),
                (
                    "Kuah rempah segar yang dikentalkan taburan koya gurih dari kerupuk udang dan bawang putih.",
                    "Fragrant turmeric broth enriched with savory prawn-cracker and garlic koya powder.",
                ),
            ),
            (
                ("Suwiran Ayam & Jeruk Nipis", "Shredded Chicken & Lime"),
                (
                    "Menjadi sumber protein utama sekaligus penyeimbang rasa lewat perasan jeruk nipis.",
                    "Acts as the main protein source while balancing richness with fresh lime.",
                ),
            ),
        ],
    },
    {
        "slug": "bakso-malang",
        "name": ("Bakso Malang", "Malang Meatball Soup"),
        "rating": "4.8",
        "region": ("Jawa Timur", "East Java"),
        "category": ("Sup & Kuah", "Soups & Broths"),
        "story": (
            "Sajian kuah kaldu hangat dari Malang yang memadukan bakso daging dengan aneka isian seperti tahu, siomay, dan pangsit goreng.",
            "A warm broth dish from Malang combining beef meatballs with savory sides like stuffed tofu, dumplings, and crispy wontons.",
        ),
        "ingr": (
            ["Bakso daging sapi", "Kuah kaldu sapi", "Tahu isi", "Pangsit goreng", "Siomay"],
            ["Beef meatballs", "Beef broth", "Stuffed tofu", "Fried wonton", "Steamed dumplings"],
        ),
        "flavor": (
            "Gurih kaldu sapi, tekstur kenyal & renyah pangsit",
            "Savory beef broth with chewy meatballs and crispy wontons",
        ),
        "spice": ("Sedang", "Medium"),
        "pair": ("Tahu isi, pangsit goreng, siomay, lontong", "Stuffed tofu, fried wonton, steamed dumplings, rice cake"),
        "parts": [
            (
                ("Kuah Kaldu Sapi", "Beef Broth"),
                (
                    "Menyatukan rasa bakso, mie/bihun, serta isian pendamping dalam satu mangkuk.",
                    "Unifies the meatballs, noodles, and side fillings in a single bowl.",
                ),
            ),
            (
                ("Bakso, Tahu & Pangsit", "Meatballs, Tofu & Wonton"),
                (
                    "Memberikan variasi tekstur kenyal, lembut, dan renyah saat disantap.",
                    "Adds contrast with chewy, soft, and crispy textures.",
                ),
            ),
        ],
    },
    {
        "slug": "bakso-wonogiri",
        "name": ("Bakso Wonogiri", "Wonogiri Meatball Soup"),
        "rating": "4.7",
        "region": ("Jawa Tengah", "Central Java"),
        "category": ("Sup & Kuah", "Soups & Broths"),
        "story": (
            "Ciri khas bakso asal Wonogiri terletak pada kuah kaldu sapi yang bening namun gurih pekat dengan aroma bawang putih yang kuat.",
            "Wonogiri-style bakso is recognized by its clear yet rich beef broth infused with aromatic garlic.",
        ),
        "ingr": (
            ["Bakso sapi", "Kuah bening bawang putih", "Mie kuning", "Bihun", "Tetelan"],
            ["Beef meatballs", "Clear garlic broth", "Yellow noodles", "Rice vermicelli", "Beef trimmings"],
        ),
        "flavor": (
            "Gurih kaldu bening daging sapi dan bawang putih",
            "Clean savory beef and roasted garlic broth",
        ),
        "spice": ("Ringan", "Mild"),
        "pair": ("Mie kuning, bihun, tetelan, sambal pedas", "Yellow noodles, rice vermicelli, beef trimmings, chili"),
        "parts": [
            (
                ("Kuah Bening Bawang Putih", "Clear Garlic Beef Broth"),
                (
                    "Kaldu sapi bening beraroma bawang putih goreng khas Wonogiri yang ringan namun gurih.",
                    "Signature Wonogiri clear beef broth infused with aromatic fried garlic.",
                ),
            ),
            (
                ("Bakso & Isian Mie/Bihun", "Meatballs & Noodle Base"),
                (
                    "Memberikan tekstur kenyal daging sapi yang berpadu dengan mie dan bihun.",
                    "Provides meaty chew paired with noodles and vermicelli.",
                ),
            ),
        ],
    },
    {
        "slug": "sate-asin",
        "name": ("Sate Asin", "Salted Savory Satay"),
        "rating": "4.7",
        "region": ("Nusantara", "Indonesia"),
        "category": ("Sate", "Satay"),
        "story": (
            "Varian sate yang menonjolkan cita rasa asin gurih bumbu marinasi dan aroma bakaran arang tanpa dominasi saus kacang manis.",
            "A satay variation highlighting savory-salted spice marinades and charcoal aroma without heavy sweet peanut sauce.",
        ),
        "ingr": (
            ["Tusukan daging marinasi", "Bawang merah", "Cabai", "Jeruk limau", "Bumbu asin gurih"],
            ["Marinated skewers", "Shallots", "Chili", "Kaffir lime", "Savory-salted seasoning"],
        ),
        "flavor": (
            "Asin gurih rempah bakar, smoky arang",
            "Savory-salted spiced grill with charcoal smoke",
        ),
        "spice": ("Sedang", "Medium"),
        "pair": ("Lontong, irisan bawang merah-cabai, jeruk limau", "Rice cake, sliced shallots-chili, kaffir lime"),
        "parts": [
            (
                ("Daging Marinasi & Bakaran Arang", "Marinated Skewers & Charcoal Grill"),
                (
                    "Menonjolkan rasa asin-gurih bumbu tanpa saus kacang pekat, berpadu aroma arang.",
                    "Highlights savory-salted spice marinade and charcoal aroma without heavy peanut sauce.",
                ),
            ),
            (
                ("Bawang, Cabai & Jeruk Limau", "Shallots, Chili & Kaffir Lime"),
                (
                    "Memberi kesegaran dan aksen pedas-asam yang mengangkat rasa gurih sate.",
                    "Adds freshness and tangy-spicy lift to the savory skewers.",
                ),
            ),
        ],
    },
    {
        "slug": "ketoprak",
        "name": ("Ketoprak (Opsional)", "Ketoprak (Optional)"),
        "rating": "4.6",
        "region": ("DKI Jakarta", "Jakarta"),
        "category": ("Katalog Opsional", "Optional Dish"),
        "story": (
            "Hidangan opsional berbahan tahu, bihun, lontong, dan tauge yang disiram bumbu kacang bawang putih serta kecap manis.",
            "An optional dish of tofu, rice vermicelli, rice cake, and bean sprouts topped with garlic peanut sauce and sweet soy sauce.",
        ),
        "ingr": (
            ["Tahu goreng", "Bihun", "Lontong & tauge", "Bumbu kacang", "Kecap manis"],
            ["Fried tofu", "Rice vermicelli", "Rice cake & bean sprouts", "Peanut sauce", "Sweet soy sauce"],
        ),
        "flavor": (
            "Gurih manis kacang, segar tauge & mentimun",
            "Savory-sweet peanut sauce, crisp bean sprouts & cucumber",
        ),
        "spice": ("Sedang", "Medium"),
        "pair": ("Kerupuk, bawang goreng, kerupuk mi", "Crackers, fried shallots, noodle crackers"),
        "parts": [
            (
                ("Bumbu Kacang Ulek & Tauge", "Freshly Ground Peanut Sauce & Bean Sprouts"),
                (
                    "Saus kacang bawang putih kental yang menyatukan tahu goreng, bihun, lontong, dan tauge segar.",
                    "Thick garlic-peanut sauce binding fried tofu, vermicelli, rice cake, and crisp sprouts.",
                ),
            ),
            (
                ("Tahu, Bihun & Kerupuk", "Tofu, Vermicelli & Crackers"),
                (
                    "Memadukan tekstur lembut, kenyal, dan renyah dalam satu piring.",
                    "Combines soft, chewy, and crunchy textures in one plate.",
                ),
            ),
        ],
    },
]