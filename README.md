# Aplikasi CRUD Database dengan Kriptografi Stream XOR

## 1. Deskripsi Project

Project ini merupakan aplikasi CRUD (Create, Read, Update, Delete) berbasis web menggunakan Python Flask dan database MySQL.

Aplikasi ini menerapkan algoritma kriptografi Stream XOR untuk mengenkripsi data sebelum disimpan ke dalam database. Dengan demikian, data yang tersimpan di database berbentuk ciphertext dan dapat dikembalikan menjadi plaintext melalui proses dekripsi.

## 2. Teknologi yang Digunakan

- Python
- Flask
- MySQL / MariaDB
- PyMySQL
- Python-dotenv
- Algoritma Kriptografi Stream XOR
- Visual Studio Code

## 3. Fitur Aplikasi

Aplikasi memiliki beberapa fitur utama:

1. **Create:** Menambahkan data nama dan email.
2. **Read:** Menampilkan data yang telah tersimpan.
3. **Update:** Mengubah data nama dan email.
4. **Delete:** Menghapus data dari database.
5. **Enkripsi:** Mengenkripsi data menggunakan Stream XOR sebelum disimpan ke database.
6. **Dekripsi:** Mengembalikan ciphertext menjadi data asli saat ditampilkan.

## 4. Struktur Database

Nama database: `db_stream_xor`

Nama tabel: `contacts`

Struktur tabel:

| Kolom | Tipe Data |
|---|---|
| id | INT, AUTO_INCREMENT, PRIMARY KEY |
| nonce | BINARY(16) |
| ciphertext | BLOB |
| created_at | TIMESTAMP |

File database tersedia dalam `database.sql`.

## 5. Cara Instalasi

1. Install Python.
2. Install XAMPP.
3. Jalankan Apache dan MySQL melalui XAMPP.
4. Buka phpMyAdmin.
5. Buat database dengan nama `db_stream_xor`.
6. Import file `database.sql` ke database tersebut.
7. Buka folder project melalui Visual Studio Code.
8. Buka terminal dan jalankan:

```bash
python -m pip install -r requirements.txt
```

## 6. Konfigurasi Aplikasi

Buat file `.env` di folder utama project dan isi konfigurasi sesuai pengaturan MySQL lokal:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=db_stream_xor

XOR_SECRET_KEY=ISI_DENGAN_KUNCI_ENKRIPSI
FLASK_SECRET=ISI_DENGAN_SECRET_FLASK
```

**Catatan:** Gunakan kunci XOR yang sama dengan kunci ketika data dienkripsi. Jangan mengubah kunci tersebut jika masih ingin membaca data lama.

## 7. Cara Menjalankan Aplikasi

Jalankan perintah berikut melalui terminal VS Code:

```bash
python app.py
```

Setelah aplikasi berjalan, buka browser dan akses:

```text
http://127.0.0.1:5000
```

## 8. Cara Kerja Kriptografi Stream XOR

Proses enkripsi dilakukan dengan menggabungkan plaintext dengan keystream menggunakan operasi XOR.

Secara sederhana:

**Enkripsi:**

Ciphertext = Plaintext XOR Keystream

**Dekripsi:**

Plaintext = Ciphertext XOR Keystream

Aplikasi menghasilkan nonce acak 16 byte untuk setiap proses enkripsi. Keystream dibangkitkan menggunakan SHA-256 berdasarkan kunci rahasia, nonce, dan counter.

## 9. Kesimpulan

Aplikasi ini menunjukkan penerapan kriptografi Stream XOR pada sistem CRUD berbasis web dengan database MySQL. Data dienkripsi sebelum disimpan dan didekripsi ketika ditampilkan kembali kepada pengguna.

Project ini dibuat sebagai implementasi pembelajaran kriptografi dan pengelolaan database.

---

**Repository GitHub:** https://github.com/ZeroSide66/crud-stream-xor