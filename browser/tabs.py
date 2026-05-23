from PyQt6.QtWidgets import QTabWidget

from PyQt6.QtCore import QUrl

from PyQt6.QtWebEngineWidgets import (
    QWebEngineView
)

from PyQt6.QtWebEngineCore import (
    QWebEnginePage
)


class BrowserTabs(QTabWidget):
    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window

        self.setDocumentMode(True)

        self.setTabsClosable(True)

        self.tabCloseRequested.connect(
            self.close_tab
        )

        self.currentChanged.connect(
            self.current_tab_changed
        )

        self.add_browser_tab()

    def add_browser_tab(
        self,
        url="https://google.com"
    ):
        browser = QWebEngineView()

        page = QWebEnginePage(
            self.main_window.profile,
            browser
        )

        browser.setPage(page)

        browser.setUrl(QUrl(url))

        index = self.addTab(
            browser,
            "Nova Aba"
        )

        self.setCurrentIndex(index)

        browser.titleChanged.connect(
            lambda title,
            browser=browser:
            self.update_tab_title(
                browser,
                title
            )
        )

        browser.urlChanged.connect(
            self.main_window.update_url
        )

        browser.loadStarted.connect(
            lambda:
            self.main_window.navbar.set_loading(
                True
            )
        )

        browser.loadFinished.connect(
            lambda:
            self.main_window.navbar.set_loading(
                False
            )
        )

    def close_tab(self, index):
        if self.count() <= 1:
            return

        self.removeTab(index)

    def current_tab_changed(self, index):
        browser = self.currentWidget()

        if browser:
            self.main_window.update_url(
                browser.url()
            )

    def update_tab_title(
        self,
        browser,
        title
    ):
        index = self.indexOf(browser)

        self.setTabText(
            index,
            title[:20]
        )