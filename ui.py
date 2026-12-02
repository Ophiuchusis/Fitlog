"""
Modul ui.py
Membangun antarmuka pengguna berbasis web menggunakan library Streamlit.
"""

from datetime import date
import streamlit as st


class WorkoutAppUI:
    """Class pengelola antarmuka aplikasi FitLog berbasis Streamlit."""

    def __init__(self, service):
        """Inisialisasi layanan data workout."""
        self.service = service

    def jalankan(self):
        """Merender seluruh komponen form input, filter, pencarian, pengurutan, dan tabel."""
        st.set_page_config(page_title="FitLog - Workout Tracker", layout="centered")
        st.title("FitLog: Pencatat Aktivitas Olahraga & Kalori")

        # --- Bagian 1: Form Tambah Catatan Latihan ---
        with st.form("form_tambah_latihan", clear_on_submit=True):
            st.subheader("Tambah Catatan Latihan")
            col1, col2 = st.columns(2)
            with col1:
                tanggal = st.text_input(
                    "Tanggal (YYYY-MM-DD)",
                    value=date.today().strftime("%Y-%m-%d"),
                )
                kategori = st.selectbox(
                    "Kategori",
                    ["Kardio", "Kekuatan", "Core", "Fleksibilitas"],
                )
            with col2:
                nama_latihan = st.text_input(
                    "Nama Latihan",
                    placeholder="Contoh: Lari Pagi 5 KM",
                )
                kalori = st.text_input(
                    "Kalori Terbakar (kkal)",
                    placeholder="Contoh: 250",
                )

            tombol_simpan = st.form_submit_button("+ Simpan Latihan")
            if tombol_simpan:
                try:
                    self.service.tambah_latihan(tanggal, nama_latihan, kategori, kalori)
                    st.success("Catatan latihan berhasil disimpan!")
                except ValueError as err:
                    st.error(f"Validasi Gagal: {err}")

        st.divider()

        # --- Bagian 2: Kontrol Pencarian, Filter & Pengurutan ---
        st.subheader("Riwayat Aktivitas Latihan")
        c1, c2, c3 = st.columns(3)
        with c1:
            kata_kunci = st.text_input("Cari Nama Latihan", placeholder="Ketik kata kunci...")
        with c2:
            filter_kategori = st.selectbox(
                "Filter Kategori",
                ["Semua", "Kardio", "Kekuatan", "Core", "Fleksibilitas"],
            )
        with c3:
            opsi_urut = st.selectbox(
                "Urutkan Kalori",
                ["Default", "Kalori Terbesar", "Kalori Terkecil"],
            )

        # Proses pencarian (Linear Search) & filter (**kwargs)
        if kata_kunci.strip():
            data_tampil = self.service.cari_latihan(kata_kunci)
            if filter_kategori != "Semua":
                data_tampil = [
                    item for item in data_tampil
                    if item["Kategori"].lower() == filter_kategori.lower()
                ]
        else:
            data_tampil = self.service.filter_data(Kategori=filter_kategori)

        # Proses pengurutan (Optimized Bubble Sort + lambda)
        if opsi_urut == "Kalori Terbesar":
            data_tampil = self.service.urutkan_latihan(
                data_sumber=data_tampil,
                key_func=lambda item: item["Kalori_Terbakar"],
                reverse=True,
            )
        elif opsi_urut == "Kalori Terkecil":
            data_tampil = self.service.urutkan_latihan(
                data_sumber=data_tampil,
                key_func=lambda item: item["Kalori_Terbakar"],
                reverse=False,
            )

        # --- Bagian 3: Tabel Data & Ringkasan Total Kalori (*args) ---
        st.dataframe(data_tampil, use_container_width=True, hide_index=True)

        daftar_kalori = [item["Kalori_Terbakar"] for item in data_tampil]
        total_kalori = self.service.hitung_total_kalori(*daftar_kalori)
        st.metric(
            label="Total Kalori Terbakar",
            value=f"{total_kalori} kkal",
            delta=f"{len(data_tampil)} Sesi Latihan",
        )
