from PyQt6.QtWidgets import QMainWindow

from PyQt6.QtCore import QUrl

from PyQt6.QtWebEngineCore import (
    QWebEngineProfile
)

from browser.tabs import BrowserTabs
from browser.extensions import ExtensionManager
from browser.navbar import NavigationBar
from browser.downloads import DownloadManager


class BrowserWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Bratec Browser")

        self.resize(1400, 900)

        # PROFILE
        self.profile = (
            QWebEngineProfile.defaultProfile()
        )

        # NAVBAR PRIMEIRO
        self.navbar = NavigationBar(self)

        self.addToolBar(self.navbar)

        # TABS DEPOIS
        self.tabs = BrowserTabs(self)

        self.setCentralWidget(self.tabs)

        # DOWNLOADS
        self.download_manager = (
            DownloadManager(self)
        )

        self.download_manager.setup_downloads(
            self.profile
        )

        # EXTENSÕES
        self.extension_manager = (
            ExtensionManager(self)
        )

        self.extension_manager.load_extensions()

    def update_url(self, qurl):
        self.navbar.update_url(qurl)

    def go_home(self):
        self.tabs.currentWidget().setUrl(
            QUrl("https://google.com")
        )

    def show_downloads(self):
        self.download_manager.show_window()