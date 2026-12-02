"""
Modul test_workout.py
Pengujian unit otomatis menggunakan unittest untuk menguji logika data,
validasi, pencarian, dan pengurutan secara terpisah dari UI.
"""

import os
import unittest
from storage import StorageManager
from services import WorkoutService


class TestWorkoutService(unittest.TestCase):
    """Class pengujian untuk fungsi inti pada WorkoutService."""

    def setUp(self):
        """Menyiapkan file CSV sementara berisi 3 data awal sebelum setiap pengujian."""
        self.test_file = "test_temp_workout.csv"
        self.storage = StorageManager(filepath=self.test_file)
        self.service = WorkoutService(storage=self.storage)

        self.service.tambah_latihan("2026-11-20", "Lari Pagi", "Kardio", "300")
        self.service.tambah_latihan("2026-11-21", "Push Up", "Kekuatan", "150")
        self.service.tambah_latihan("2026-11-22", "Plank", "Core", "90")

    def tearDown(self):
        """Menghapus file CSV sementara setelah pengujian selesai."""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_01_tambah_dan_muat_data(self):
        """Menguji penyimpanan permanen ke CSV dan pembacaan ulang data."""
        service_baru = WorkoutService(storage=StorageManager(filepath=self.test_file))
        self.assertEqual(len(service_baru.data), 3)
        self.assertEqual(service_baru.data[0]["Nama_Latihan"], "Lari Pagi")

    def test_02_validasi_raise_error(self):
        """Menguji raise ValueError saat kalori <= 0 atau kolom kosong."""
        with self.assertRaises(ValueError):
            self.service.tambah_latihan("2026-11-22", "Jogging", "Kardio", "-50")

        with self.assertRaises(ValueError):
            self.service.tambah_latihan("2026-11-22", "", "Kardio", "100")

    def test_03_hitung_total_kalori_args(self):
        """Menguji penjumlahan total kalori menggunakan *args."""
        total = self.service.hitung_total_kalori(300, 150, 90)
        self.assertEqual(total, 540)

    def test_04_pencarian_linear_search(self):
        """Menguji pencarian kata kunci (case-insensitive) pada Nama_Latihan."""
        hasil = self.service.cari_latihan("push")
        self.assertEqual(len(hasil), 1)
        self.assertEqual(hasil[0]["ID"], "WRK-002")

    def test_05_pengurutan_bubble_sort_lambda(self):
        """Menguji pengurutan kalori terbesar ke terkecil menggunakan lambda."""
        terurut = self.service.urutkan_latihan(
            key_func=lambda item: item["Kalori_Terbakar"],
            reverse=True,
        )
        daftar_kalori = [item["Kalori_Terbakar"] for item in terurut]
        self.assertEqual(daftar_kalori, [300, 150, 90])


if __name__ == "__main__":
    unittest.main()
