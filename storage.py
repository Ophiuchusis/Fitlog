"""
Modul storage.py
Mengelola penyimpanan permanen data workout menggunakan file CSV
dengan context manager 'with open()' dan penanganan error file.
"""

import csv


class StorageManager:
    """Class untuk mengelola operasi baca dan tulis file CSV."""

    def __init__(self, filepath="data_workout.csv"):
        """Inisialisasi lokasi file CSV dan daftar nama kolom."""
        self.filepath = filepath
        self.headers = ["ID", "Tanggal", "Nama_Latihan", "Kategori", "Kalori_Terbakar"]

    def muat_data(self):
        """
        Membaca data dari file CSV menggunakan mode 'r'.
        Jika file belum ada, otomatis membuat file baru dengan header (mode 'w').
        """
        data_workout = []
        try:
            # Membaca file CSV dengan context manager
            with open(self.filepath, mode="r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for baris in reader:
                    baris["Kalori_Terbakar"] = int(baris["Kalori_Terbakar"])
                    data_workout.append(baris)
        except FileNotFoundError:
            # Membuat file baru beserta header jika belum tersedia
            self.simpan_semua(data_workout)
        except (ValueError, KeyError) as err:
            # Menangani isi file CSV yang rusak agar program tidak crash
            raise ValueError(f"Format data pada file '{self.filepath}' rusak: {err}")

        return data_workout

    def simpan_semua(self, data_list):
        """Menulis header dan seluruh data ke file CSV menggunakan mode 'w'."""
        with open(self.filepath, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=self.headers)
            writer.writeheader()
            writer.writerows(data_list)

    def tambah_satu_baris(self, record):
        """Menambahkan satu catatan baru ke akhir file CSV menggunakan mode 'a'."""
        with open(self.filepath, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=self.headers)
            writer.writerow(record)
