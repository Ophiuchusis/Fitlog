# FitLog — Log Aktivitas Olahraga & Kalori

Aplikasi web interaktif berbasis **Python** dan **Streamlit** untuk mencatat, mencari, menyaring, dan mengurutkan riwayat aktivitas olahraga serta estimasi kalori yang terbakar setiap hari. Proyek ini disusun untuk memenuhi Ujian Akhir Semester (UAS) / Praktikum (UAP) mata kuliah **Pemrograman Terstruktur**.

---

## Fitur Utama Aplikasi
1. **Pencatatan Latihan Baru:** Form input tanggal, nama latihan, kategori (*Kardio, Kekuatan, Core, Fleksibilitas*), dan estimasi kalori terbakar dengan validasi input otomatis.
2. **Penyimpanan Permanen (CSV):** Seluruh data tersimpan otomatis ke dalam file `data_workout.csv` menggunakan konteks manager `with open()`.
3. **Pencarian Kata Kunci (*Linear Search*):** Mencari riwayat latihan berdasarkan nama aktivitas secara *case-insensitive*.
4. **Filter Kategori Dinamis (`**kwargs`):** Menyaring tampilan tabel berdasarkan kategori latihan tertentu.
5. **Pengurutan Data (*Optimized Bubble Sort* + `lambda`):** Mengurutkan data latihan dari kalori terbesar ke terkecil maupun sebaliknya dengan mekanisme *early-exit*.
6. **Rekapitulasi Total Kalori (`*args`):** Menghitung akumulasi total kalori terbakar secara dinamis dari data yang sedang ditampilkan.

---

## Struktur Modul Proyek

```text
workout_tracker_streamlit/
├── main.py              # Entry point utama untuk menjalankan aplikasi Streamlit
├── ui.py                # Class WorkoutAppUI (Antarmuka pengguna berbasis Streamlit)
├── services.py          # Class WorkoutService (CRUD, *args, **kwargs, Searching, Sorting)
├── storage.py           # Class StorageManager (Operasi baca/tulis file CSV & error handling)
├── validasi.py          # Fungsi validasi input dengan raise ValueError
├── test_workout.py      # Pengujian unit otomatis menggunakan unittest (5 test case)
├── data_workout.csv     # File penyimpanan data tabular permanen
├── requirements.txt     # Daftar library eksternal yang dibutuhkan
└── README.md            # Dokumentasi proyek
```

---

## Skema Tabular Data (`data_workout.csv`)

| Kolom | Tipe Data | Deskripsi | Contoh Nilai |
| :--- | :--- | :--- | :--- |
| `ID` | `str` | Kode unik otomatis setiap catatan latihan | `WRK-001` |
| `Tanggal` | `str` | Tanggal pelaksanaan latihan (`YYYY-MM-DD`) | `2026-11-22` |
| `Nama_Latihan` | `str` | Nama aktivitas fisik yang dilakukan | `Lari Pagi 5 KM` |
| `Kategori` | `str` | Jenis latihan (*Kardio / Kekuatan / Core / Fleksibilitas*) | `Kardio` |
| `Kalori_Terbakar` | `int` | Estimasi kalori terbakar dalam satuan kkal | `320` |

---

## Cara Instalasi & Menjalankan Aplikasi

1. **Pastikan Python sudah terpasang** (disarankan Python 3.9 ke atas).
2. **Instal library Streamlit:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Jalankan aplikasi web Streamlit:**
   ```bash
   streamlit run main.py
   ```
4. **Jalankan pengujian unit (*Unit Testing*):**
   ```bash
   python -m unittest -v test_workout.py
   ```