from flask import Flask, jsonify, request, send_from_directory, redirect
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='.')
CORS(app)

# ==============================================================================
# DATA IN-MEMORY (3 ENTITAS TANPA DATABASE SESUAI KETENTUAN TUGAS 9)
# ==============================================================================
users = []

guides = [
    {
        "id": 1,
        "nama": "Budi Santoso",
        "kota": "Bandung",
        "spesialisasi": "Wisata Alam & Kawah",
        "tarif": 350000,
        "jadwal": "Tersedia",
        "rating": 4.9
    },
    {
        "id": 2,
        "nama": "Siti Rahma",
        "kota": "Yogyakarta",
        "spesialisasi": "Sejarah & Budaya",
        "tarif": 300000,
        "jadwal": "Tersedia",
        "rating": 4.8
    },
    {
        "id": 3,
        "nama": "Andi Wijaya",
        "kota": "Bali",
        "spesialisasi": "Pantai & Kuliner",
        "tarif": 450000,
        "jadwal": "Penuh",
        "rating": 5.0
    }
]

bookings = [
    {
        "id": 1,
        "wisatawan": "Fauzan Ahmad Choiry",
        "pemandu": "Budi Santoso",
        "kota": "Bandung",
        "tanggal": "2026-12-05",
        "ulasan": "Pemandu sangat ramah dan tepat waktu!",
        "rating": 5.0,
        "status": "Selesai"
    }
]

# ==============================================================================
# 0. HALAMAN FRONT-END VIA HTTP (http://127.0.0.1:5000)
# ==============================================================================
@app.route('/')
def root():
    return redirect('/login.html')

@app.route('/login.html')
def serve_login():
    return send_from_directory('.', 'login.html')

@app.route('/dashboard.html')
def serve_dashboard():
    return send_from_directory('.', 'dashboard.html')

# ==============================================================================
# 1. ENDPOINT HTTP API: AUTENTIKASI (REGISTER, LOGIN, UPDATE PROFIL)
# ==============================================================================
@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    if not data.get("nama") or not data.get("email") or not data.get("password"):
        return jsonify({"status": "error", "message": "Semua kolom wajib diisi!"}), 400

    for u in users:
        if u["email"] == data.get("email"):
            return jsonify({"status": "error", "message": "Email sudah terdaftar!"}), 400

    new_user = {
        "id": len(users) + 1,
        "nama": data.get("nama"),
        "email": data.get("email"),
        "password": data.get("password"),
        "role": "Wisatawan"
    }
    users.append(new_user)
    return jsonify({"status": "success", "message": "Pendaftaran berhasil! Silakan masuk.", "user": new_user}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    for u in users:
        if u["email"] == data.get("email") and u["password"] == data.get("password"):
            return jsonify({"status": "success", "message": "Login berhasil!", "user": u}), 200
    return jsonify({"status": "error", "message": "Email atau kata sandi salah!"}), 401

@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    for u in users:
        if u["id"] == user_id:
            u["nama"] = data.get("nama", u["nama"])
            u["email"] = data.get("email", u["email"])
            return jsonify({"status": "success", "message": "Profil diperbarui!", "user": u}), 200
    return jsonify({"status": "error", "message": "User tidak ditemukan"}), 404

# ==============================================================================
# 2. ENDPOINT HTTP API: CRUD PEMANDU WISATA (ENTITAS GUIDES)
# ==============================================================================
@app.route('/api/guides', methods=['GET'])
def get_guides():
    keyword = request.args.get('q', '').lower()
    if keyword:
        filtered = [
            g for g in guides
            if keyword in g["nama"].lower() or keyword in g["kota"].lower() or keyword in g["spesialisasi"].lower()
        ]
        return jsonify(filtered), 200
    return jsonify(guides), 200

@app.route('/api/guides', methods=['POST'])
def add_guide():
    data = request.json
    new_guide = {
        "id": max([g["id"] for g in guides], default=0) + 1,
        "nama": data.get("nama"),
        "kota": data.get("kota"),
        "spesialisasi": data.get("spesialisasi", "Wisata Umum"),
        "tarif": int(data.get("tarif", 250000)),
        "jadwal": data.get("jadwal", "Tersedia"),
        "rating": 5.0
    }
    guides.append(new_guide)
    return jsonify({"status": "success", "message": "Pemandu berhasil ditambahkan!", "data": new_guide}), 201

@app.route('/api/guides/<int:guide_id>', methods=['PUT'])
def update_guide(guide_id):
    data = request.json
    for g in guides:
        if g["id"] == guide_id:
            g["nama"] = data.get("nama", g["nama"])
            g["kota"] = data.get("kota", g["kota"])
            g["tarif"] = int(data.get("tarif", g["tarif"]))
            g["jadwal"] = data.get("jadwal", g["jadwal"])
            return jsonify({"status": "success", "message": "Data pemandu diperbarui!", "data": g}), 200
    return jsonify({"status": "error", "message": "Pemandu tidak ditemukan"}), 404

@app.route('/api/guides/<int:guide_id>', methods=['DELETE'])
def delete_guide(guide_id):
    global guides
    guides = [g for g in guides if g["id"] != guide_id]
    return jsonify({"status": "success", "message": "Pemandu berhasil dihapus!"}), 200

# ==============================================================================
# 3. ENDPOINT HTTP API: CRUD RESERVASI & ULASAN (USERS + GUIDES)
# ==============================================================================
@app.route('/api/bookings', methods=['GET'])
def get_bookings():
    return jsonify(bookings), 200

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    data = request.json
    guide_name = data.get("pemandu")
    kota = "Indonesia"
    for g in guides:
        if g["nama"] == guide_name:
            kota = g["kota"]
            break

    new_booking = {
        "id": max([b["id"] for b in bookings], default=0) + 1,
        "wisatawan": data.get("wisatawan", "Wisatawan"),
        "pemandu": guide_name,
        "kota": kota,
        "tanggal": data.get("tanggal"),
        "ulasan": data.get("ulasan", "Belum ada ulasan"),
        "rating": float(data.get("rating", 5.0)),
        "status": "Terkonfirmasi"
    }
    bookings.append(new_booking)
    return jsonify({"status": "success", "message": "Reservasi berhasil dibuat!", "data": new_booking}), 201

@app.route('/api/bookings/<int:booking_id>', methods=['DELETE'])
def delete_booking(booking_id):
    global bookings
    bookings = [b for b in bookings if b["id"] != booking_id]
    return jsonify({"status": "success", "message": "Reservasi dibatalkan!"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)