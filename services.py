"""
Modul services.py
Berisi class WorkoutService untuk mengelola logika tambah data, perhitungan
total kalori (*args), filter (**kwargs), pencarian (Linear Search), dan
pengurutan (Optimized Bubble Sort dengan lambda).
"""

from validasi import validasi_input_latihan


class WorkoutService:
    """Class pengelola logika pemrosesan data aktivitas olahraga."""

    def __init__(self, storage):
        """Inisialisasi layanan dan memuat data awal dari StorageManager."""
        self.storage = storage
        self.data = self.storage.muat_data()

    def _buat_id_baru(self):
        """Membuat kode ID unik otomatis berurutan (contoh: WRK-001)."""
        if not self.data:
            return "WRK-001"
        nomor_terakhir = max(int(item["ID"].split("-")[1]) for item in self.data)
        return f"WRK-{nomor_terakhir + 1:03d}"

    def tambah_latihan(self, tanggal, nama_latihan, kategori, kalori):
        """Memvalidasi input, menyimpan record baru ke memori, dan menulis ke CSV."""
        kalori_valid = validasi_input_latihan(tanggal, nama_latihan, kategori, kalori)
        record_baru = {
            "ID": self._buat_id_baru(),
            "Tanggal": tanggal.strip(),
            "Nama_Latihan": nama_latihan.strip(),
            "Kategori": kategori.strip(),
            "Kalori_Terbakar": kalori_valid,
        }
        self.data.append(record_baru)
        self.storage.tambah_satu_baris(record_baru)
        return record_baru

    def hitung_total_kalori(self, *daftar_kalori):
        """Menjumlahkan sejumlah nilai kalori menggunakan argumen variadic *args."""
        total = 0
        for nilai in daftar_kalori:
            total += nilai
        return total

    def filter_data(self, **kriteria):
        """Menyaring data berdasarkan pasangan kolom=nilai dinamis (**kwargs)."""
        hasil = self.data
        for kolom, nilai in kriteria.items():
            if nilai and nilai != "Semua":
                hasil = [
                    item for item in hasil
                    if str(item.get(kolom, "")).lower() == str(nilai).lower()
                ]
        return hasil

    def cari_latihan(self, kata_kunci, kolom="Nama_Latihan"):
        """
        Mencari data menggunakan algoritma Linear Search (case-insensitive)
        berdasarkan kata kunci pada kolom target.
        """
        kunci = kata_kunci.strip().lower()
        if not kunci:
            return list(self.data)

        hasil = []
        # Pemeriksaan berurutan elemen demi elemen (Linear Search)
        for item in self.data:
            if kunci in str(item.get(kolom, "")).lower():
                hasil.append(item)
        return hasil

    def urutkan_latihan(
        self,
        data_sumber=None,
        key_func=lambda item: item["Kalori_Terbakar"],
        reverse=True,
    ):
        """
        Mengurutkan data menggunakan algoritma Optimized Bubble Sort (early-exit)
        dengan fungsi lambda sebagai kunci pembanding dinamis.
        """
        hasil = list(self.data if data_sumber is None else data_sumber)
        n = len(hasil)

        for i in range(n):
            swapped = False  # Flag optimasi untuk berhenti lebih awal jika sudah terurut
            for j in range(0, n - i - 1):
                kiri = key_func(hasil[j])
                kanan = key_func(hasil[j + 1])

                perlu_tukar = (kiri < kanan) if reverse else (kiri > kanan)
                if perlu_tukar:
                    hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                    swapped = True

            if not swapped:
                break

        return hasil
