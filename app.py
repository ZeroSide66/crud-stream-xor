import os
import json
import hashlib
import secrets

import pymysql
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET", "secret-flask")

# Konfigurasi database MySQL
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "db_stream_xor",
    "cursorclass": pymysql.cursors.DictCursor
}

# Kunci rahasia untuk Stream XOR
SECRET_KEY = os.getenv("XOR_SECRET_KEY", "kunci-rahasia-stream-xor").encode()
print("Kunci yang digunakan:", SECRET_KEY)
print("Lokasi .env:", os.path.abspath(".env"))
print("File .env ditemukan:", os.path.exists(".env"))

def koneksi():
    return pymysql.connect(**DB_CONFIG)


# Membuat keystream menggunakan SHA-256
def generate_keystream(nonce, panjang):
    hasil = b""
    counter = 0

    while len(hasil) < panjang:
        blok = hashlib.sha256(
            SECRET_KEY + nonce + counter.to_bytes(8, "big")
        ).digest()

        hasil += blok
        counter += 1

    return hasil[:panjang]


# Proses enkripsi XOR
def enkripsi(teks):
    data = teks.encode("utf-8")
    nonce = secrets.token_bytes(16)

    keystream = generate_keystream(nonce, len(data))

    ciphertext = bytes(
        a ^ b for a, b in zip(data, keystream)
    )

    return nonce, ciphertext


# Proses dekripsi XOR
def dekripsi(nonce, ciphertext):
    keystream = generate_keystream(nonce, len(ciphertext))

    plaintext = bytes(
        a ^ b for a, b in zip(ciphertext, keystream)
    )

    return plaintext.decode("utf-8")


# READ - Menampilkan data
@app.route("/")
def index():
    db = koneksi()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM contacts ORDER BY id DESC")
    rows = cursor.fetchall()

    contacts = []

    for row in rows:
        try:
            plaintext = dekripsi(row["nonce"], row["ciphertext"])
            data = json.loads(plaintext)

            contacts.append({
                "id": row["id"],
                "nama": data["nama"],
                "email": data["email"]
            })

            print(f"ID {row['id']}: BERHASIL DEKRIPSI")

        except Exception as e:
            print(f"ID {row['id']}: GAGAL DEKRIPSI - {e}")

    cursor.close()
    db.close()

    return render_template("index.html", contacts=contacts)

# CREATE - Menambahkan data
@app.route("/tambah", methods=["POST"])
def tambah():
    nama = request.form["nama"].strip()
    email = request.form["email"].strip()

    if not nama or not email:
        flash("Nama dan email wajib diisi.")
        return redirect(url_for("index"))

    data = json.dumps({
        "nama": nama,
        "email": email
    }, ensure_ascii=False)

    nonce, ciphertext = enkripsi(data)

    db = koneksi()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO contacts (nonce, ciphertext) VALUES (%s, %s)",
        (nonce, ciphertext)
    )

    db.commit()
    cursor.close()
    db.close()

    flash("Data berhasil ditambahkan!")
    return redirect(url_for("index"))


# UPDATE - Mengubah data
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    db = koneksi()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM contacts WHERE id=%s", (id,))
    row = cursor.fetchone()

    if not row:
        cursor.close()
        db.close()
        return redirect(url_for("index"))

    if request.method == "POST":
        nama = request.form["nama"].strip()
        email = request.form["email"].strip()

        data = json.dumps({
            "nama": nama,
            "email": email
        }, ensure_ascii=False)

        nonce, ciphertext = enkripsi(data)

        cursor.execute(
            "UPDATE contacts SET nonce=%s, ciphertext=%s WHERE id=%s",
            (nonce, ciphertext, id)
        )

        db.commit()
        cursor.close()
        db.close()

        flash("Data berhasil diperbarui!")
        return redirect(url_for("index"))

    data = json.loads(
        dekripsi(row["nonce"], row["ciphertext"])
    )

    cursor.close()
    db.close()

    return render_template("edit.html", contact={
        "id": id,
        "nama": data["nama"],
        "email": data["email"]
    })


# DELETE - Menghapus data
@app.route("/hapus/<int:id>", methods=["POST"])
def hapus(id):
    db = koneksi()
    cursor = db.cursor()

    cursor.execute("DELETE FROM contacts WHERE id=%s", (id,))

    db.commit()
    cursor.close()
    db.close()

    flash("Data berhasil dihapus!")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
