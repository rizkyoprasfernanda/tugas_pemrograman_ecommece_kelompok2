from flask import Flask, render_template, abort

app = Flask(__name__)

# DATA PRODUK
# Saya menambahkan field 'description' dan 'specs' ke data asli Anda
products = [
    {
        "id": 1,
        "name": "NVIDIA GeForce RTX 4090",
        "category": "Kartu Grafis",
        "price": "Rp 28.500.000",
        "image": "vga4090.png",
        "description": "Kartu grafis monster untuk gaming 8K dan rendering berat. Arsitektur Ada Lovelace terbaru.",
        "specs": ["VRAM 24GB GDDR6X", "CUDA Cores: 16384", "Boost Clock: 2.52 GHz"]
    },
    {
        "id": 2,
        "name": "Intel Core i9-13900K",
        "category": "Processor",
        "price": "Rp 9.200.000",
        "image": "i9.jpeg",
        "description": "Prosesor desktop tercepat untuk gaming dan kreator konten. Multitasking tanpa batas.",
        "specs": ["24 Cores (8P + 16E)", "32 Threads", "Max Turbo 5.8 GHz"]
    },
    {
        "id": 3,
        "name": "Asus ROG Strix Z790-E",
        "category": "Motherboard",
        "price": "Rp 7.800.000",
        "image": "strix.jpg",
        "description": "Motherboard gaming premium dengan dukungan DDR5, PCIe 5.0 dan fitur overclocking canggih.",
        "specs": ["Socket LGA1700", "WiFi 6E Built-in", "Aura Sync RGB"]
    },
    {
        "id": 4,
        "name": "Corsair Vengeance 32GB DDR5",
        "category": "RAM",
        "price": "Rp 2.100.000",
        "image": "veagence.jpeg",
        "description": "Memori DDR5 kecepatan tinggi untuk performa PC maksimal dan loading game cepat.",
        "specs": ["Speed 5600MHz", "Kit 2x16GB", "Intel XMP 3.0 Ready"]
    },
    {
        "id": 5,
        "name": "Samsung 990 Pro 2TB SSD",
        "category": "Storage",
        "price": "Rp 3.500.000",
        "image": "ssdsamsung2.jpg",
        "description": "SSD NVMe Gen4 tercepat dari Samsung, ideal untuk PS5 atau PC High-End.",
        "specs": ["Read Speed 7450 MB/s", "Write Speed 6900 MB/s", "Interface PCIe 4.0"]
    },
    {
        "id": 6,
        "name": "NZXT H9 Flow Case",
        "category": "Casing",
        "price": "Rp 2.400.000",
        "image": "case.jpg",
        "description": "Casing dual-chamber dengan aliran udara terbaik dan estetika kaca tempered.",
        "specs": ["Support ATX, Micro-ATX", "Include 4 Fans Quiet", "Tempered Glass Panel"]
    },
    {
        "id": 7,
        "name": "Cooling Fan RGB",
        "category": "Fan",
        "price": "Rp 500.000",
        "image": "fan.jpg",
        "description": "Kipas pendingin tambahan dengan lampu RGB yang bisa disinkronisasi.",
        "specs": ["Ukuran 120mm", "Low Noise Design", "Addressable RGB"]
    },
    {
        "id": 8,
        "name": "PC Rakitan Sultan",
        "category": "Computer",
        "price": "Rp 50.000.000",
        "image": "pcrakit.jpg",
        "description": "Paket PC Rakitan siap pakai spek rata kanan. Tinggal colok dan main.",
        "specs": ["RTX 4090 + i9 13900K", "RAM 64GB DDR5", "SSD 4TB NVMe"]
    },
    {
        "id": 9,
        "name": "SSD Samsung 1TB",
        "category": "Storage",
        "price": "Rp 1.000.000",
        "image": "ssdsamsung.jpg",
        "description": "SSD SATA III yang andal untuk upgrade laptop atau PC lama Anda.",
        "specs": ["Kapasitas 1TB", "Speed up to 560MB/s", "Form Factor 2.5 Inch"]
    }
]

# --- DATA PAKET RAKITAN PC (Tambahkan di bawah variable 'products') ---
pc_builds = [
    {
        "id": 1,
        "name": "Paket Office & Pelajar",
        "price": "Rp 4.500.000",
        "image": "pc_pelajar.jpg",
        "description": "PC hemat daya untuk kebutuhan administrasi, skripsi, dan browsing. Booting cepat dengan SSD.",
        "components": [
            {"part": "Processor", "item": "Intel Core i3-12100"},
            {"part": "Motherboard", "item": "ASRock H610M-HDV"},
            {"part": "RAM", "item": "8GB DDR4 3200MHz"},
            {"part": "Storage", "item": "SSD 256GB NVMe"},
            {"part": "Casing", "item": "Standard Office Case + PSU 400W"},
            {"part": "Bonus", "item": "Instalasi Windows 10 Trial + Office"}
        ]
    },
    {
        "id": 2,
        "name": "Paket Gamer Mainstream",
        "price": "Rp 12.800.000",
        "image": "pc_gaming.jpg",
        "description": "Siap libas game AAA di resolusi 1080p rata kanan. Cocok juga untuk editing video ringan.",
        "components": [
            {"part": "Processor", "item": "Intel Core i5-12400F"},
            {"part": "VGA", "item": "NVIDIA RTX 4060 8GB"},
            {"part": "Motherboard", "item": "MSI B760M Bomber"},
            {"part": "RAM", "item": "16GB (2x8GB) DDR4 3200MHz"},
            {"part": "Storage", "item": "SSD 512GB NVMe Gen4"},
            {"part": "PSU", "item": "550W 80+ Bronze"},
            {"part": "Casing", "item": "Gaming Case mATX + 3 Fan RGB"}
        ]
    },
    {
        "id": 3,
        "name": "Paket Sultan Creator",
        "price": "Rp 45.000.000",
        "image": "pc_dewa.jpeg",
        "description": "Workstation monster untuk rendering 3D, coding berat, dan gaming 4K tanpa kompromi.",
        "components": [
            {"part": "Processor", "item": "Intel Core i9-14900K"},
            {"part": "VGA", "item": "NVIDIA RTX 4080 Super 16GB"},
            {"part": "Motherboard", "item": "ASUS ROG Strix Z790-F"},
            {"part": "RAM", "item": "64GB (2x32GB) DDR5 6000MHz"},
            {"part": "Storage", "item": "Samsung 990 Pro 2TB NVMe"},
            {"part": "Cooler", "item": "NZXT Kraken 360mm AIO"},
            {"part": "PSU", "item": "850W 80+ Gold Modular"},
            {"part": "Casing", "item": "Lian Li O11 Dynamic Evo"}
        ]
    }
]

# --- ROUTES (Jalur URL) ---

@app.route('/')
def home():
    return render_template('index.html', products=products)

# 1. Route untuk Halaman Detail
@app.route('/produk/<int:product_id>')
def product_detail(product_id):
    # Mencari produk yang ID-nya cocok
    product = next((p for p in products if p['id'] == product_id), None)
    if product is None:
        return abort(404) # Tampilkan halaman error jika ID tidak ketemu
    return render_template('detail.html', product=product)

# 2. Route untuk Keranjang
@app.route('/keranjang')
def cart():
    return render_template('cart.html')

# 3. Route untuk Login
@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/rakitan')
def rakitan():
    return render_template('rakitan.html', builds=pc_builds)

# 2. Halaman Detail Paket Rakitan
@app.route('/rakitan/<int:build_id>')
def rakitan_detail(build_id):
    # Cari paket berdasarkan ID
    build = next((b for b in pc_builds if b['id'] == build_id), None)
    if build is None:
        return abort(404)
    return render_template('detail_rakitan.html', build=build)

# --- Tambahkan ini di app.py (di bawah route rakitan) ---

# 5. Route Halaman Cara Belanja
@app.route('/cara-belanja')
def cara_belanja():
    return render_template('cara_belanja.html')

# 6. Route Halaman Konfirmasi Pembayaran
@app.route('/konfirmasi-pembayaran')
def konfirmasi_pembayaran():
    return render_template('konfirmasi.html')

if __name__ == '__main__':
    app.run(debug=True)