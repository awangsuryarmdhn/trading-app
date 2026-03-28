# 🚀 Panduan Setup MongoDB Atlas - Bahasa Indonesia

## 📝 Langkah-Langkah Setup (GRATIS)

### Step 1: Buat Akun MongoDB Atlas

1. **Buka browser** dan kunjungi: https://www.mongodb.com/cloud/atlas/register
2. **Daftar akun baru**:
   - Gunakan email Anda
   - Atau sign up dengan Google/GitHub
3. **Isi form registrasi** dan verifikasi email

### Step 2: Buat Database Cluster (GRATIS)

1. Setelah login, klik **"Build a Database"** atau **"Create"**
2. **Pilih FREE tier**: 
   - Klik **"M0 FREE"** (jangan pilih yang bayar!)
   - Storage: 512 MB (cukup untuk jutaan ticker)
3. **Pilih Cloud Provider**:
   - **AWS**, Google Cloud, atau Azure (pilih salah satu)
4. **Pilih Region**:
   - Untuk Indonesia, pilih: **Singapore (ap-southeast-1)** (paling dekat)
   - Atau: **Mumbai** / **Sydney**
5. **Cluster Name**:
   - Biarkan default (Cluster0) atau ganti (contoh: TickerDB)
6. Klik **"Create Cluster"** (tunggu 3-5 menit)

### Step 3: Buat Database User

1. Di dashboard, klik **"Database Access"** (menu kiri)
2. Klik **"+ ADD NEW DATABASE USER"**
3. **Authentication Method**: Password
4. Isi:
   - **Username**: `admin_ticker` (atau terserah Anda)
   - **Password**: 
     - Klik "Autogenerate Secure Password" ATAU
     - Buat password sendiri (min. 8 karakter)
     - **⚠️ SIMPAN password ini!** (akan dipakai nanti)
5. **Database User Privileges**:
   - Pilih: **"Read and write to any database"**
6. Klik **"Add User"**

### Step 4: Setup Network Access (Izinkan Akses)

1. Di dashboard, klik **"Network Access"** (menu kiri)
2. Klik **"+ ADD IP ADDRESS"**
3. **Pilih**: "Allow Access from Anywhere"
   - Atau klik: **"0.0.0.0/0"**
   - Comment: "Development access"
4. Klik **"Confirm"**

> ⚠️ **Catatan**: Untuk production, gunakan IP spesifik, bukan 0.0.0.0/0

### Step 5: Dapatkan Connection String

1. Klik **"Database"** (menu kiri)
2. Pada cluster Anda, klik tombol **"Connect"**
3. Pilih **"Connect your application"**
4. **Driver**: Python
5. **Version**: 3.12 or later
6. **Copy connection string**:
   ```
   mongodb+srv://<username>:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```
7. **PENTING**: 
   - Ganti `<username>` dengan username Anda (contoh: admin_ticker)
   - Ganti `<password>` dengan password Anda

**Contoh hasil akhir**:
```
mongodb+srv://admin_ticker:MySecretPass123@cluster0.abc123.mongodb.net/?retryWrites=true&w=majority
```

### Step 6: Konfigurasi di Aplikasi

1. **Copy file `.env.example` ke `.env`**:
   ```bash
   copy .env.example .env
   ```

2. **Edit file `.env`** dengan Notepad/VS Code:
   ```env
   MONGODB_URI=mongodb+srv://admin_ticker:MySecretPass123@cluster0.abc123.mongodb.net/?retryWrites=true&w=majority
   MONGODB_DATABASE=trading_app
   ```

3. **Simpan file** (pastikan nama file `.env`, bukan `.env.txt`)

### Step 7: Install Dependencies

Buka Command Prompt/Terminal di folder project, jalankan:

```bash
pip install pymongo dnspython python-dotenv
```

Atau install semua dependencies sekaligus:

```bash
pip install -r requirements.txt
```

### Step 8: Upload Data ke MongoDB

Jalankan script upload:

```bash
python tools\upload_tickers_to_mongodb.py
```

**Output yang diharapkan**:
```
🚀 Starting MongoDB upload process...
📡 Connecting to MongoDB Atlas...
✅ Connected to MongoDB Atlas successfully!
📂 Loading data from: F:\0x0\data\tickers.json
📊 Total tickers to upload: 279
📤 Uploading tickers to MongoDB...
✅ Uploaded 279 tickers successfully!
🔍 Creating search indexes...
✅ Indexes created!
💾 Saving metadata...
✅ Metadata saved!

🎉 UPLOAD COMPLETE!
============================================================
📊 Total Tickers: 279
🇺🇸 US Stocks: 129
🇮🇩 Indonesia Stocks: 107
₿ Cryptocurrency: 43
```

### Step 9: Test Koneksi

Test apakah koneksi berhasil:

```bash
python tools\test_mongodb_connection.py
```

**Output yang diharapkan**:
```
🧪 Testing MongoDB Connection...
============================================================
📡 Connecting to MongoDB Atlas...
✅ Connection successful!
📚 Database: trading_app
📂 Collections: ['tickers', 'metadata']
📊 Total tickers in database: 279
```

### Step 10: Jalankan Aplikasi

Sekarang Anda bisa jalankan aplikasi dengan MongoDB!

**Cara 1** - Batch File (Windows):
```bash
RUN_WEB_APP_MONGODB.bat
```

**Cara 2** - Command Line:
```bash
streamlit run streamlit\backtest_app_mongodb.py
```

**Cara 3** - Python Module:
```bash
python -m streamlit run streamlit\backtest_app_mongodb.py
```

## ✅ Selesai!

Aplikasi akan terbuka di browser: **http://localhost:8501**

Sekarang Anda punya:
- ☁️ Database cloud gratis (MongoDB Atlas)
- 🔍 Search 279+ ticker secara real-time
- ⚡ Query cepat dengan indexing
- 🌐 Akses dari mana saja

---

## 🔧 Troubleshooting

### Error: "ServerSelectionTimeoutError"

**Penyebab**: Tidak bisa connect ke MongoDB

**Solusi**:
1. Cek Network Access di MongoDB Atlas (pastikan 0.0.0.0/0 sudah ditambahkan)
2. Cek connection string di file `.env` sudah benar
3. Cek koneksi internet Anda
4. Tunggu beberapa menit (cluster mungkin masih starting)

### Error: "Authentication failed"

**Penyebab**: Username/password salah

**Solusi**:
1. Cek username dan password di file `.env`
2. Pastikan tidak ada spasi berlebih
3. Pastikan user sudah dibuat di Database Access
4. Coba generate password baru di MongoDB Atlas

### Error: "ModuleNotFoundError: No module named 'pymongo'"

**Penyebab**: Library belum terinstall

**Solusi**:
```bash
pip install pymongo dnspython python-dotenv
```

### Error: "'tickers' collection not found"

**Penyebab**: Data belum diupload

**Solusi**:
```bash
python tools\upload_tickers_to_mongodb.py
```

### File .env tidak terbaca

**Penyebab**: Nama file salah atau lokasi salah

**Solusi**:
1. Pastikan nama file **`.env`** (dengan titik di depan)
2. Pastikan file ada di root folder (F:\0x0\.env)
3. Pastikan bukan `.env.txt` atau `.env.example`
4. Cek dengan command: `dir .env`

---

## 💡 Tips

1. **Simpan connection string** di tempat aman
2. **Jangan share** file `.env` ke orang lain
3. **Backup database** secara berkala
4. **Free tier** sudah cukup untuk 279 ticker (bahkan bisa lebih!)
5. **Monitor usage** di MongoDB Atlas dashboard

## 📞 Butuh Bantuan?

- Baca: **[README_MONGODB.md](README_MONGODB.md)** (English version)
- Cek: **[Troubleshooting](#-troubleshooting)** di atas
- MongoDB Docs: https://docs.mongodb.com/

---

**Selamat mencoba!** 🎉
