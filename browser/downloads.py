import os

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QListWidget,
    QLabel,
    QPushButton,
    QFileDialog,
    QMessageBox
)

from PyQt6.QtCore import QObject


class DownloadManager(QObject):
    def __init__(self, browser_window):
        super().__init__()

        self.browser_window = browser_window

        self.downloads = []

        self.download_window = DownloadWindow()

    def setup_downloads(self, profile):
        profile.downloadRequested.connect(
            self.handle_download
        )

    def handle_download(self, download):
        save_path, _ = QFileDialog.getSaveFileName(
            self.browser_window,
            "Salvar arquivo",
            download.downloadFileName()
        )

        if not save_path:
            return

        download.setDownloadDirectory(
            os.path.dirname(save_path)
        )

        download.setDownloadFileName(
            os.path.basename(save_path)
        )

        download.accept()

        item_text = (
            f"Baixando: "
            f"{download.downloadFileName()}"
        )

        self.download_window.add_download(item_text)

        download.finished.connect(
            lambda:
            self.download_finished(
                download.downloadFileName()
            )
        )

    def download_finished(self, filename):
        self.download_window.add_download(
            f"Concluído: {filename}"
        )

        QMessageBox.information(
            self.browser_window,
            "Download",
            f"{filename} foi baixado!"
        )

    def show_window(self):
        self.download_window.show()


class DownloadWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Downloads")

        self.resize(500, 400)

        self.layout = QVBoxLayout()

        self.label = QLabel("Lista de downloads")

        self.layout.addWidget(self.label)

        self.list_widget = QListWidget()

        self.layout.addWidget(self.list_widget)

        self.clear_btn = QPushButton(
            "Limpar downloads"
        )

        self.clear_btn.clicked.connect(
            self.list_widget.clear
        )

        self.layout.addWidget(self.clear_btn)

        self.setLayout(self.layout)

    def add_download(self, text):
        self.list_widget.addItem(text)