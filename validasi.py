"""
Modul validasi.py
Berfungsi memvalidasi input pengguna sebelum diproses ke layanan data.
"""


def validasi_input_latihan(tanggal, nama_latihan, kategori, kalori):
    """
    Memvalidasi field wajib dan memastikan kalori berupa bilangan bulat positif.
    Mengangkat ValueError jika input tidak valid.
    """
    # Pastikan tidak ada kolom teks yang kosong
    if not tanggal.strip() or not nama_latihan.strip() or not kategori.strip():
        raise ValueError("Semua kolom (Tanggal, Nama Latihan, Kategori) wajib diisi!")

    # Pastikan input kalori dapat dikonversi ke bilangan bulat
    try:
        nilai_kalori = int(kalori)
    except ValueError:
        raise ValueError("Kalori terbakar harus berupa angka bulat!")

    # Pastikan nilai kalori lebih besar dari 0
    if nilai_kalori <= 0:
        raise ValueError("Kalori terbakar harus lebih besar dari 0 kkal!")

    return nilai_kalori
