## 🔐 Base64 Multi-Layers Encoder & Decoder

Sebuah script Python untuk **encode dan decode file Python** dengan **multiple layers base64**.  
Tujuan utama script ini adalah untuk obfuscation ringan atau sekadar belajar bagaimana **encoding/decoding berlapis** bekerja.

Dibuat oleh **YukiSmall (@nnafis20_)**  

---

## ✨ Fitur
- ✅ Encode file Python menjadi **executable file** dengan pilihan:
  - **Simple (satu baris `exec`)**
  - **Full (dengan fungsi decode internal)**
- ✅ Multi-layer Base64 (1–10 lapisan)
- ✅ Auto-decode (mendeteksi 1–10 lapis otomatis)
- ✅ Output bisa langsung dijalankan (`python output.py`)
- ✅ Cross-platform (Windows, Linux, Termux)
- ✅ Menyediakan menu interaktif (CLI)

---

## 📖 Apa itu Base64 Multi-Layers?

**Base64** adalah metode encoding biner → teks agar data bisa ditransmisikan dengan aman.  
Contoh sederhana:

```python
import base64

data = "hello world".encode()
encoded = base64.b64encode(data)
print(encoded.decode())  # aGVsbG8gd29ybGQ=
```

Jika dilakukan berulang kali (multi-layers), string akan semakin panjang dan lebih sulit dikenali secara langsung.
Script ini memanfaatkan konsep itu untuk membuat file Python yang sudah di-encode berlapis, lalu bisa di-decode otomatis saat dijalankan.

---

## 🚀 Cara Install

Clone repository:

git clone https://github.com/AmmarrBN/b64multilayer_enc.git
cd b64multilayer_enc

Jalankan dengan Python 3:

python b64multilayer.py

> ⚠️ Pastikan Python 3 sudah terpasang (python3 --version).

---

## 🛠 Cara Penggunaan

## 1. Encode file

Pilih menu 1. Encode to Executable Python

Input: file Python asli (example.py)

Output: file hasil encode (output.py)

Pilih jumlah lapisan base64 (1–10)

Pilih style encode:

1 → Simple (satu baris)

2 → Full (dengan fungsi decode)

---

## Contoh:
```python
python main.py

📤 ENCODE TO EXECUTABLE PYTHON
File input: example.py
File output: encoded.py
Jumlah lapis base64 (1-10, default: 1): 3
Pilih style encoding: 1

Output:

✓ Berhasil di-encode 3 lapis!
✓ File executable: encoded.py
💡 Cara jalankan: python encoded.py
```

---

## 2. Decode file
```python
Pilih menu 2. Decode File (auto 1-10 lapis)
Script akan mencoba decode sampai menemukan hasil asli.

Contoh:

python main.py

📥 DECODE FILE (AUTO 1-10 LAPIS)
File input: encoded.py
File output: decoded.py
🚀 Memulai auto decode...

Output:

🔍 Mencoba decode dari 1-10 lapis base64...
✓ Berhenti di 3 lapis (sudah bukan base64)
✓ Berhasil di-decode 3 lapis!
✓ File executable tersimpan: decoded.py
💡 Jalankan dengan: python decoded.py
```

---

## 3. Keluar

Pilih menu 3. Keluar (Exit).

---

## 📂 Struktur File
```sh
.
├── main.py     # Script utama
├── example.py  # File contoh (opsional)
└── README.md   # Dokumentasi
```

---

## ⚠️ Catatan

Script ini bukan pengganti real obfuscator. Base64 encoding mudah di-decode kembali.

Cocok untuk belajar encoding, atau membuat executable Python simple.

Gunakan dengan bijak.

---

## 👨‍💻 Author
Created by [YukiSmall](https://github.com/AmmarrBN) — [@nnafis20_](https://instagram.com/nnafis20_)

---
