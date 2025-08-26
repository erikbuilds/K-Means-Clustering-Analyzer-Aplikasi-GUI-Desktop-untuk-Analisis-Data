import pandas as pd
from PySide6.QtWidgets import QFileDialog


def choose_file():
    """Fungsi untuk memilih file CSV/XLSX dan membacanya sebagai DataFrame."""
    options = QFileDialog.Options()
    file_name, _ = QFileDialog.getOpenFileName(
        None,  # Tidak ada referensi ke self
        "Pilih File",
        "",
        "CSV Files (*.csv);;Excel Files (*.xlsx)",
        options=options)

    if file_name:
        try:
            if file_name.endswith('.csv'):
                data = pd.read_csv(file_name)
            elif file_name.endswith('.xlsx'):
                data = pd.read_excel(file_name)
            else:
                print("Format file tidak didukung!")
                return None, None

            return file_name, data  # Kembalikan file_name dan data

        except Exception as e:
            print(f"Error saat membaca file: {e}")
            return None, None

    return None, None
