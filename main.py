"""
Modul main.py
Titik masuk utama (entry point) untuk menjalankan aplikasi web FitLog dengan Streamlit.
"""

import os
import streamlit as st
from storage import StorageManager
from services import WorkoutService
from ui import WorkoutAppUI


def main():
    """Menginisialisasi modul aplikasi dan menjalankan antarmuka Streamlit."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "data_workout.csv")

    try:
        storage = StorageManager(filepath=csv_path)
        service = WorkoutService(storage=storage)
        app = WorkoutAppUI(service=service)
        app.jalankan()
    except ValueError as err:
        st.error(f"Kesalahan File Data: {err}")


if __name__ == "__main__":
    main()
