from file_handler import choose_file
import sys
import pandas as pd
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QFileDialog,
    QTableWidgetItem,
    QHBoxLayout,
    QCheckBox,
    QGridLayout,
)
from sklearn.decomposition import PCA
from PySide6.QtGui import QMouseEvent
from PySide6.QtCore import Qt, QPoint
from ui.ui_design import Ui_MainWindow
from sklearn.cluster import KMeans
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from sklearn.manifold import TSNE
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QVBoxLayout, QMessageBox
from PySide6.QtWidgets import QVBoxLayout, QFrame
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt
from groq import Groq
from PySide6.QtWidgets import QPushButton, QLabel, QVBoxLayout, QStackedLayout, QDialog, QTextEdit
import os
from dotenv import load_dotenv

load_dotenv()
selected_columns = []


class AIAnalysisWindow(QDialog):

    def __init__(self, ai_result, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Analisis AI")
        self.setGeometry(100, 100, 600, 400)  # Atur ukuran window

        # Layout utama
        layout = QVBoxLayout()

        # TextEdit untuk menampilkan hasil AI
        self.text_edit = QTextEdit()
        self.text_edit.setReadOnly(True)  # Hanya baca
        self.text_edit.setText(ai_result)
        layout.addWidget(self.text_edit)

        self.setLayout(layout)


class CorrelationWindow(QMainWindow):
    """Window untuk menampilkan heatmap korelasi."""

    def __init__(self, data):
        super().__init__()
        self.setWindowTitle("Correlation Heatmap")
        self.setGeometry(100, 100, 800, 700)  # Ukuran window

        # Filter hanya kolom numerik
        numeric_data = data.select_dtypes(include=["number"])

        # Hitung korelasi
        correlation_matrix = numeric_data.corr()

        # Buat figure untuk heatmap
        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        sns.heatmap(correlation_matrix,
                    annot=True,
                    fmt=".2f",
                    cmap="coolwarm",
                    linewidths=0.5,
                    ax=ax,
                    annot_kws={"size": 7})
        # Konversi ke Canvas Qt
        self.canvas = FigureCanvas(fig)
        self.setCentralWidget(self.canvas)


class MainWindow(QMainWindow):

    def __init__(self):
        super(MainWindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self._is_dragging = False
        self._drag_position = QPoint()
        self.k_value = 2  #
        self.optimal_k = 2
        self.label_encoders = {}

        # DataSet
        self.data = None
        self.cluster_summary = None

        self.ui.optimasi_k.stateChanged.connect(self.toggle_spinBox)
        self.ui.spinBox.valueChanged.connect(self.update_k_value)

        self.ui.choose.clicked.connect(self.handle_choose_file)
        self.ui.cluster.clicked.connect(self.on_button_cluster)
        self.ui.pushButton_3.clicked.connect(self.download_result)
        self.ui.close.setStyleSheet("""
                image: url('./images/close.png');
                background-repeat: no-repeat;
                background-position: center;
                background-size: contain;
        """)

        self.ui.close.setFixedSize(30, 30)
        self.ui.close.mousePressEvent = self.close_window
        self.ui.left_content.setStyleSheet("border: none;")
        self.ui.frame_8.setStyleSheet("border: none;")
        self.ui.frame_4.setStyleSheet("border: none;")
        self.ui.contect.setStyleSheet("border: none;")
        self.ui.frame.setStyleSheet("border: none;")

        # Hubungkan event perubahan pilihan ke fungsi update_distribution
        # self.ui.comboBox.connect(self.populate_comboBox_with_columns)
        self.ui.comboBox.currentTextChanged.connect(
            lambda: self.display_distribution(self.data,
                                              self.ui.comboBox.currentText()))

    def handle_choose_file(self):
        file_name, data = choose_file()  # Panggil fungsi dari file_handler.py
        if data is not None:
            self.data = data  # Simpan data ke dalam class
            self.ui.shape_import.setText(
                f"Data Shape: {data.shape[0]} rows, {data.shape[1]} columns")
            self.display_data_in_table(data)  # Panggil fungsi tampilan
            self.display_checkboxes(data)  # Tampilkan checkbox untuk kolom
        else:
            print("Tidak ada file yang dipilih atau terjadi error.")

    def update_comboBox_categori(self):
        """Memperbarui isi comboBox kategori berdasarkan hasil clustering 
        dan menampilkan kolom yang sudah dipilih sebelumnya."""

        self.ui.comboBox.clear()  # Kosongkan comboBox sebelum mengisi ulang

        if hasattr(self, 'data') and isinstance(
                self.data, pd.DataFrame) and not self.data.empty:
            self.ui.comboBox.addItems(
                self.data.columns)  # Tambahkan semua kolom ke comboBox
            self.ui.comboBox.setStyleSheet(
                "background-color: white; border: 1px solid black;  height: 30px; color: black"
            )

            # Pilih item yang sudah dipilih sebelumnya jika masih ada dalam kolom dataset
            selected_columns_filtered = [
                col for col in selected_columns if col in self.data.columns
            ]

            if selected_columns_filtered:
                index = self.ui.comboBox.findText(
                    selected_columns_filtered[0]
                )  # Ambil item pertama yang dipilih
                if index != -1:
                    self.ui.comboBox.setCurrentIndex(
                        index)  # Set default pilihan
        else:
            QMessageBox.warning(self, "Peringatan",
                                "Dataset belum dimuat atau kosong.")

    def update_k_value(self, value):

        if not self.ui.optimasi_k.isChecked():
            self.k_value = value

    def update_k_value(self, value):
        if self.ui.optimasi_k.isChecked():
            self.k_value = self.optimal_k  # Gunakan K hasil optimasi
        else:
            self.k_value = value  # Gunakan K dari input manual

    def toggle_spinBox(self):
        """Sembunyikan spinBox jika checkbox dicentang, tampilkan jika tidak dicentang"""
        if self.ui.optimasi_k.isChecked():
            self.ui.frame_nilaiK.hide()
        else:
            self.ui.frame_nilaiK.show()

    def close_window(self, event):
        self.close()

    def mousePressEvent(self, event: QMouseEvent):

        if event.button() == Qt.LeftButton:
            # Menyimpan posisi awal mouse saat klik
            self._is_dragging = True
            self._drag_position = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event: QMouseEvent):
        if self._is_dragging:
            # Menggerakkan jendela sesuai posisi mouse
            delta = event.globalPosition().toPoint() - self._drag_position
            self.move(self.pos() + delta)
            self._drag_position = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event: QMouseEvent):
        self._is_dragging = False

    def display_data_in_table(self, data):
        if data is None or data.empty:
            print("Data kosong atau tidak valid.")
            return

        row_count, col_count = data.shape
        self.ui.table_import.setRowCount(row_count)
        self.ui.table_import.setColumnCount(col_count)
        self.ui.table_import.setHorizontalHeaderLabels(data.columns)
        self.ui.table_import.verticalHeader().setVisible(False)

        self.ui.table_import.setStyleSheet("""
            QTableWidget {
                border: none;  /* Hilangkan border */
                background-color: #ffffff;  /* Warna dasar untuk tabel */
                font-size: 8px;  /* Ukuran font lebih kecil */
            }
            QTableWidget::item {
                padding: 1px;  /* Padding lebih kecil */
            }
            QHeaderView::section {
                background-color: rgb(39, 125, 112);
                color: white;
                font-weight: bold;
                padding: 2px;  /* Padding lebih kecil untuk header */
            }
            QTableWidget::item:selected {
                background-color: #80C9F4;  /* Warna saat item dipilih */
            }
            QTableWidget::item:hover {
                background-color: #e0f7fa;  /* Hover effect untuk item */
            }
            QTableWidget::item:nth-child(odd) {
                background-color: #f2f2f2;  /* Warna untuk baris ganjil */
            }
            QTableWidget::item:nth-child(even) {
                background-color: #ffffff;  /* Warna untuk baris genap */
            }
        """)

        # Mengaktifkan scroll bar jika data melebihi ukuran tabel
        self.ui.table_import.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff)
        self.ui.table_import.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        for row in range(row_count):
            for col in range(col_count):
                item = QTableWidgetItem(str(data.iloc[row, col]))
                if isinstance(data.iloc[row, col], (int, float)):
                    item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                else:
                    item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)

                self.ui.table_import.setItem(row, col, item)

        # Memanggil resize setelah semua item ditambahkan untuk meningkatkan performa
        self.ui.table_import.resizeColumnsToContents()
        self.ui.table_import.resizeRowsToContents()

    def display_checkboxes(self, data):
        if data is None or data.empty:
            print("Data kosong atau tidak valid.")
            return

        # Widget untuk scroll area
        scroll_widget = self.ui.scrollArea_checkbox.widget()

        self.ui.scrollArea_checkbox.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff)
        self.ui.scrollArea_checkbox.setVerticalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff)  # Aktifkan scrollbar vertikal

        # Gunakan QGridLayout untuk 3 kolom
        layout = scroll_widget.layout()

        if layout is None:
            layout = QGridLayout(scroll_widget)
            scroll_widget.setLayout(layout)

        while layout.count():
            child = layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        # Tambahkan checkbox "Select All" di bagian atas
        select_all_checkbox = QCheckBox("Select All")
        select_all_checkbox.toggled.connect(self.on_select_all_toggled)
        select_all_checkbox.setStyleSheet("""
            color: rgb(39, 125, 112);
            font-weight: bold;
            font-size: 14px;
        """)
        layout.addWidget(
            select_all_checkbox, 0, 0, 1,
            3)  # Letakkan "Select All" di baris pertama, tiga kolom

        # Tambahkan checkbox untuk setiap kolom dalam data
        self.checkboxes = []
        for index, column_name in enumerate(data.columns):
            checkbox = QCheckBox(column_name)
            checkbox.toggled.connect(self.on_checkbox_toggled)
            checkbox.setStyleSheet("""
                color: rgb(39, 125, 112);
                font-size: 12px;
            """)
            checkbox.setToolTip(
                f"Centang untuk memilih kolom {column_name}")  # Tooltip
            self.checkboxes.append(checkbox)

            # Hitung posisi baris dan kolom (3 kolom per baris)
            row, col = divmod(index, 3)
            layout.addWidget(checkbox, row + 1, col)

        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        print("Checkbox berhasil ditampilkan.")

    def on_select_all_toggled(self, checked):
        global selected_columns
        """Mengatur semua checkbox sesuai dengan status toggle Select All."""
        for checkbox in self.checkboxes:
            checkbox.setChecked(checked)

    def on_checkbox_toggled(self):
        """Menangani perubahan status checkbox dan memperbarui daftar kolom yang dipilih."""
        checkbox = self.sender()
        global selected_columns

        if checkbox.isChecked():
            if checkbox.text() not in selected_columns:
                selected_columns.append(
                    checkbox.text())  # Tambahkan kolom jika belum ada
        else:
            if checkbox.text() in selected_columns:
                selected_columns.remove(
                    checkbox.text())  # Hapus jika tidak dipilih

    def update_comboBox_categori(self):
        """Memperbarui isi comboBox kategori berdasarkan hasil clustering dan menampilkan distribusi."""
        self.ui.comboBox.clear()  # Kosongkan comboBox sebelum mengisi ulang

        # Set style ComboBox agar terlihat lebih baik
        self.ui.comboBox.setStyleSheet(
            "background-color: white; border: 1px solid black; height: 30px; color: black;"
        )

        if hasattr(self, 'data') and isinstance(
                self.data, pd.DataFrame) and not self.data.empty:
            # Tambahkan hanya kolom yang valid (selain 'Cluster')
            kategori_kolom = [
                col for col in self.data.columns if col != "Cluster"
            ]
            self.ui.comboBox.addItems(
                kategori_kolom)  # Tambahkan kolom kategori

            # Pastikan ada item yang bisa dipilih
            if kategori_kolom:
                self.ui.comboBox.setCurrentIndex(
                    0)  # Pilih item pertama sebagai default
                self.display_distribution(
                    self.data,
                    kategori_kolom[0])  # Tampilkan distribusi pertama
        else:
            QMessageBox.warning(self, "Peringatan",
                                "Dataset belum dimuat atau kosong.")

    def on_button_cluster(self):
        global selected_columns

        self.ui.pushButton_3.setEnabled(False)

        if self.ui.optimasi_k.isChecked():
            self.k_value = self.optimal_k
        else:
            self.k_value = self.ui.spinBox.value()

        print(f"Nilai k yang dipilih: {self.k_value}")

        # Pastikan kolom yang dipilih valid
        selected_columns = [
            col for col in selected_columns if col in self.data.columns
        ]
        if not selected_columns:
            print("Tidak ada kolom yang valid untuk clustering.")
            return

        data_for_clustering = self.data[selected_columns].copy()
        data_for_clustering.dropna(inplace=True)
        data_for_clustering.drop_duplicates(inplace=True)

        # Pastikan dataset tidak kosong setelah pembersihan
        if data_for_clustering.empty:
            print(
                "Dataset kosong setelah pembersihan. Tidak dapat melakukan clustering."
            )
            return

        # Label Encoding untuk kolom kategori
        le = LabelEncoder()
        for column in data_for_clustering.columns:
            if data_for_clustering[column].dtype == 'object':
                le = LabelEncoder()
                data_for_clustering[column] = le.fit_transform(
                    data_for_clustering[column])
                self.label_encoders[column] = le

        silhouette_scores = []
        optimal_k = 2
        max_score = -1

        K_range = range(2, 11)
        for k in K_range:
            kmeans = KMeans(n_clusters=k,
                            random_state=42,
                            init='k-means++',
                            n_init=10)
            labels = kmeans.fit_predict(data_for_clustering)
            score = silhouette_score(data_for_clustering, labels)
            silhouette_scores.append(score)

            if score > max_score:
                max_score = score
                optimal_k = k

        self.optimal_k = optimal_k
        print(
            f"Jumlah cluster optimal berdasarkan Silhouette Score: {self.optimal_k}"
        )

        if self.ui.optimasi_k.isChecked():
            self.k_value = self.optimal_k

        kmeans = KMeans(n_clusters=self.k_value,
                        random_state=42,
                        init='k-means++',
                        n_init=10)
        kmeans.fit(data_for_clustering)

        # Tambahkan hasil clustering ke dataset asli
        self.data.loc[data_for_clustering.index, 'Cluster'] = kmeans.labels_
        data_for_clustering["Cluster"] = kmeans.labels_
        columns_to_display = ['Cluster'] + selected_columns
        columns_to_display = [
            col for col in columns_to_display if col in self.data.columns
        ]
        self.display_pca_plot(data_for_clustering, kmeans.labels_)
        # **Label Encoding untuk seluruh dataset sebelum groupby**
        for column in self.data.columns:
            if self.data[column].dtype == 'object':
                self.data[column] = le.fit_transform(self.data[column])

        cluster_summary = self.data.groupby('Cluster').mean(numeric_only=True)
        self.groupBy(cluster_summary, self.data)

        self.display_data_result(self.data[columns_to_display])

        self.display_silhouette_plot(silhouette_scores, self.optimal_k)
        self.display_cluster_distribution(kmeans.labels_, self.data)
        self.update_comboBox_categori()
        self.display_distribution(data_for_clustering)
        self.ui.pushButton_3.setEnabled(True)

    def display_distribution(self, data, kolom_kategori=None):
        """Menampilkan distribusi kategori berdasarkan cluster dalam PySide6."""

        # Pastikan label_encoders tersedia dan kolom_kategori ada dalam dataset
        if hasattr(self,
                   "label_encoders") and kolom_kategori in self.label_encoders:
            le = self.label_encoders[kolom_kategori]
            if data[kolom_kategori].dtype in [np.int64, np.int32, np.float64]:
                try:
                    data[kolom_kategori] = le.inverse_transform(
                        data[kolom_kategori].astype(int))
                except ValueError:
                    print(
                        f"Kolom {kolom_kategori} tidak dapat di-inverse transform."
                    )

        # Hapus plot lama sebelum menambahkan yang baru
        if hasattr(self, "plot_distribusi"):
            for i in reversed(range(self.plot_distribusi.count())):
                self.plot_distribusi.itemAt(i).widget().deleteLater()
        else:
            self.plot_distribusi = QVBoxLayout(self.ui.distribution)
            self.ui.distribution.setLayout(self.plot_distribusi)

        # Buat Figure untuk plot
        fig = Figure(
            figsize=(10, 5),
            dpi=100)  # Ukuran lebih besar agar label kabupaten terbaca
        ax = fig.add_subplot(111)

        # Pastikan kolom kategori tersedia dalam dataset
        if kolom_kategori in data.columns:
            unique_categories = sorted(
                data[kolom_kategori].unique())  # Urutkan secara alfabetis

            sns.countplot(x=data[kolom_kategori],
                          hue=data["Cluster"],
                          palette="Set1",
                          order=unique_categories,
                          ax=ax)

            # Rotasi label agar terbaca dengan benar
            ax.set_xticklabels(ax.get_xticklabels(),
                               rotation=50,
                               ha="right",
                               fontsize=6)
            fig.tight_layout()
            fig.subplots_adjust(top=0.85)

            # Tambahkan label & judul
            ax.set_xlabel(kolom_kategori.replace("_", " ").title(), fontsize=9)
            ax.set_ylabel("Jumlah Data", fontsize=9)
            ax.set_title(
                f"Distribusi Cluster berdasarkan {kolom_kategori.replace('_', ' ').title()}",
                fontsize=10,
                fontweight="bold")

            # Tambahkan legend dan grid
            ax.legend(title="Cluster", fontsize=8)
            ax.grid(axis="y", linestyle="--", alpha=0.7)

            # Konversi ke PySide6 Canvas dan tambahkan ke layout
            canvas = FigureCanvas(fig)
            self.plot_distribusi.addWidget(canvas)
            self.ui.distribution.show()
        else:
            print(f"Kolom {kolom_kategori} tidak ditemukan dalam dataset.")

    def groupBy(self, cluster_summary, data):
        """Menampilkan hasil groupby('Cluster').mean() dalam bentuk heatmap di PySide6."""

        # Jika QFrame belum memiliki layout, buat satu
        if not hasattr(self, "plot_widget"):
            self.plot_widget = QFrame(self.ui.groupby)
            self.plot_layout = QVBoxLayout(self.plot_widget)
            self.ui.groupby.setLayout(self.plot_layout)

        # Hapus plot lama sebelum menambahkan yang baru
        for i in reversed(range(self.plot_layout.count())):
            self.plot_layout.itemAt(i).widget().deleteLater()

        # Membuat figure untuk heatmap
        fig = Figure(figsize=(8, 5), dpi=100)
        ax = fig.add_subplot(111)
        fig.subplots_adjust(left=0.35, right=0.95, top=0.9, bottom=0.2)

        # Plot heatmap dari cluster_summary
        sns.heatmap(cluster_summary.T,
                    annot=True,
                    fmt=".2f",
                    cmap="coolwarm",
                    linewidths=0.5,
                    ax=ax,
                    annot_kws={"size": 7})
        ax.set_title("Heatmap Rata-rata Fitur per Cluster",
                     fontsize=10,
                     fontweight="bold")
        ax.set_xlabel("Cluster", fontsize=8)
        ax.set_ylabel("Fitur", fontsize=8)
        ax.tick_params(axis="both", labelsize=7)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        ax.set_yticklabels(ax.get_yticklabels(), rotation=0, ha="right")

        # Konversi ke Canvas Qt
        canvas = FigureCanvas(fig)
        self.plot_layout.addWidget(canvas)
        self.plot_widget.show()

        # Hapus tombol lama jika ada
        for btn in ["custom_button", "correlation_button"]:
            if hasattr(self, btn):
                getattr(self, btn).deleteLater()

        # Buat tombol View Ai
        self.custom_button = QPushButton("View Ai", self.ui.groupby)
        self.custom_button.setStyleSheet(
            "background-color: black; color: white; border-radius: 10px; padding: 10px; font-weight: bold;"
        )
        self.custom_button.setFixedSize(100, 35)
        self.custom_button.move(10, 10)
        self.custom_button.clicked.connect(self.show_new_window)
        self.custom_button.show()

        # Buat tombol Corelation
        self.correlation_button = QPushButton("Corelation", self.ui.groupby)
        self.correlation_button.setStyleSheet(
            "background-color: #0056b3; color: white; border-radius: 10px; font-weight: bold; padding: 10px;"
        )
        self.correlation_button.setFixedSize(120, 35)
        self.correlation_button.move(self.ui.groupby.width() - 130,
                                     self.ui.groupby.height() - 45)
        self.correlation_button.clicked.connect(
            lambda: self.show_correlation_details(data))
        self.correlation_button.show()

        # Pastikan data berbentuk DataFrame
        df = pd.DataFrame(data) if not isinstance(
            data, pd.DataFrame) else data.copy()

        # Melakukan analisis clustering menggunakan AI
        cluster_summary = df.groupby("Cluster").mean()
        API_KEY = os.getenv("GROQ_API_KEY")
        client = Groq(api_key=API_KEY)
        data_text = cluster_summary.to_string()
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{
                "role":
                "system",
                "content":
                "Anda adalah asisten data science yang membantu menganalisis hasil clustering."
            }, {
                "role":
                "user",
                "content":
                f"Berikut adalah hasil clustering:\n{data_text}\nBuatlah kesimpulan dan saran berdasarkan data ini."
            }])
        self.ai_result = response.choices[0].message.content

    def show_correlation_details(self, data):
        """Menampilkan window baru dengan heatmap korelasi."""
        self.correlation_window = CorrelationWindow(data)
        self.correlation_window.show()

    def show_new_window(self):
        """Menampilkan hasil AI di window baru"""
        self.new_window = AIAnalysisWindow(self.ai_result)
        self.new_window.exec()  # Menampilkan dialog modal

    def display_data_result(self, data):

        if data is None or data.empty:
            print("Data kosong atau tidak valid.")
            return
        print("Menampilkan data di tabel...")

        row_count, col_count = data.shape
        self.ui.tabel_result.setRowCount(row_count)
        self.ui.tabel_result.setColumnCount(col_count)
        self.ui.tabel_result.setHorizontalHeaderLabels(data.columns)
        self.ui.tabel_result.verticalHeader().setVisible(False)

        # Styling Tabel dengan ukuran lebih kecil dan warna yang disesuaikan
        self.ui.tabel_result.setStyleSheet("""
            QTableWidget {
                border: none;  /* Hilangkan border */
                background-color: #ffffff;  /* Warna dasar untuk tabel */
                font-size: 8px;  /* Ukuran font lebih kecil */
            }
            QTableWidget::item {
                padding: 1px;  /* Padding lebih kecil */
            }
            QHeaderView::section {
                background-color: rgb(39, 125, 112);  /* Warna header */
                color: white;
                font-weight: bold;
                padding: 2px;  /* Padding lebih kecil untuk header */
            }
            QTableWidget::item:selected {
                background-color: #80C9F4;  /* Warna saat item dipilih */
            }
            QTableWidget::item:hover {
                background-color: #e0f7fa;  /* Hover effect untuk item */
            }
            QTableWidget::item:nth-child(odd) {
                background-color: #f2f2f2;  /* Warna untuk baris ganjil */
            }
            QTableWidget::item:nth-child(even) {
                background-color: #ffffff;  /* Warna untuk baris genap */
            }
        """)

        self.ui.tabel_result.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff)
        self.ui.tabel_result.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        # Tambahkan data ke dalam tabel
        for row in range(row_count):
            for col in range(col_count):
                item = QTableWidgetItem(str(data.iloc[row, col]))
                if isinstance(data.iloc[row, col], (int, float)):
                    item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                else:
                    item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)

                self.ui.tabel_result.setItem(row, col, item)

        self.ui.tabel_result.resizeColumnsToContents()
        self.ui.tabel_result.resizeRowsToContents()
        print("Data berhasil ditampilkan di tabel.")

    def download_result(self):
        if self.data is None or self.data.empty:
            print("Data kosong atau tidak valid.")
            return

        # Menampilkan dialog untuk memilih lokasi dan nama file untuk menyimpan data
        options = QFileDialog.Options()
        file_name, _ = QFileDialog.getSaveFileName(
            self,
            "Simpan Hasil Clustering",
            "",
            "CSV Files (*.csv);;All Files (*)",
            options=options)

        if file_name:
            try:
                # Menyimpan data ke file CSV
                self.data.to_csv(file_name, index=False)
                print(f"Data berhasil disimpan ke: {file_name}")
            except Exception as e:
                print(f"Error saat menyimpan file: {e}")

    def display_pca_plot(self, data_for_clustering, cluster_labels):
        # Terapkan PCA
        pca = PCA(n_components=2)
        pca_results = pca.fit_transform(data_for_clustering)

        # Visualisasi hasil PCA
        plt.figure(figsize=(4, 2))  # Ukuran plot lebih kecil
        sns.scatterplot(x=pca_results[:, 0],
                        y=pca_results[:, 1],
                        hue=cluster_labels,
                        palette=sns.color_palette("Set2",
                                                  len(set(cluster_labels))),
                        legend="full",
                        alpha=0.7)
        plt.title("PCA Clustering Visualization", fontsize=10)
        plt.xlabel("PCA 1", fontsize=8)
        plt.ylabel("PCA 2", fontsize=8)

        # Menampilkan plot di widget_pca
        canvas = FigureCanvas(plt.gcf())
        layout = self.ui.t_sne.layout()  # Mengakses layout pca
        if layout is None:
            layout = QHBoxLayout(self.ui.t_sne)
            self.ui.t_sne.setLayout(layout)

        # Hapus widget sebelumnya
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()

        layout.addWidget(canvas)  # Menambahkan plot PCA ke layout pca
        canvas.draw()

    def display_cluster_distribution(self, kmeans_labels, data):
        # Menghitung jumlah data per cluster
        cluster_counts = pd.Series(kmeans_labels).value_counts().sort_index()

        plt.figure(figsize=(4, 2))  # Ukuran plot lebih kecil
        colors = plt.cm.viridis(np.linspace(0, 1, len(cluster_counts)))
        plt.bar(cluster_counts.index, cluster_counts.values, color=colors)

        plt.title("Distribusi Klaster", fontsize=10)
        plt.xlabel("Klaster", fontsize=8)
        plt.ylabel("Jumlah Data", fontsize=8)

        # Menampilkan plot di widget distribusi_k
        canvas = FigureCanvas(plt.gcf())
        layout = self.ui.distribusi_k.layout()
        if layout is None:
            layout = QHBoxLayout(self.ui.distribusi_k)
            self.ui.distribusi_k.setLayout(layout)

        # Hapus widget sebelumnya
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()

        layout.addWidget(canvas)
        canvas.draw()

    def display_silhouette_plot(self, silhouette_scores, optimal_k=None):
        if not silhouette_scores or len(silhouette_scores) < 2:
            QMessageBox.warning(
                self.ui, "Peringatan",
                "Silhouette Score tidak tersedia atau tidak valid.")
            return

        # Jika optimal_k belum dihitung, tentukan secara otomatis
        if optimal_k is None:
            optimal_k = np.argmax(silhouette_scores) + 2  # k minimal adalah 2

        # Membuat visualisasi silhouette score
        fig, ax = plt.subplots(figsize=(4, 2))
        ax.plot(range(2,
                      len(silhouette_scores) + 2),
                silhouette_scores,
                marker='o',
                linestyle='--')
        ax.axvline(x=optimal_k,
                   color='red',
                   linestyle='--',
                   label=f'Optimal k={optimal_k}')
        ax.set_xlabel('Number of Clusters (k)', fontsize=8)
        ax.set_ylabel('Silhouette Score', fontsize=8)
        ax.set_title('Silhouette Analysis', fontsize=10)
        ax.legend(fontsize=8)

        canvas = FigureCanvas(fig)
        layout = self.ui.optimak_k.layout()

        if layout is None:
            layout = QHBoxLayout(self.ui.optimak_k)
            self.ui.optimak_k.setLayout(layout)

        # Hapus widget sebelumnya
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()

        layout.addWidget(canvas)  # Menambahkan canvas ke layout widget
        canvas.draw()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
