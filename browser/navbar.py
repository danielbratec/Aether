from PyQt6.QtWidgets import (
    QToolBar,
    QPushButton,
    QLineEdit,
    QLabel,
    QSizePolicy
)

from PyQt6.QtCore import Qt, QUrl


class NavigationBar(QToolBar):
    def __init__(self, browser_window):
        super().__init__()

        self.browser_window = browser_window

        self.setMovable(False)

        self.setup_ui()

    def setup_ui(self):

        # VOLTAR
        self.back_btn = QPushButton("←")

        self.back_btn.clicked.connect(
            self.go_back
        )

        self.addWidget(self.back_btn)

        # AVANÇAR
        self.next_btn = QPushButton("→")

        self.next_btn.clicked.connect(
            self.go_forward
        )

        self.addWidget(self.next_btn)

        # RECARREGAR
        self.reload_btn = QPushButton("⟳")

        self.reload_btn.clicked.connect(
            self.reload_page
        )

        self.addWidget(self.reload_btn)

        # HOME
        self.home_btn = QPushButton("🏠")

        self.home_btn.clicked.connect(
            self.browser_window.go_home
        )

        self.addWidget(self.home_btn)

        # NOVA ABA
        self.new_tab_btn = QPushButton("＋")

        self.new_tab_btn.clicked.connect(
            self.new_tab
        )

        self.addWidget(self.new_tab_btn)

        # URL BAR
        self.url_bar = QLineEdit()

        self.url_bar.setPlaceholderText(
            "Pesquisar no Google ou digitar URL..."
        )

        self.url_bar.returnPressed.connect(
            self.navigate
        )

        self.url_bar.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred
        )

        self.addWidget(self.url_bar)

        # DOWNLOADS
        self.download_btn = QPushButton("⬇")

        self.download_btn.clicked.connect(
            self.browser_window.show_downloads
        )

        self.addWidget(self.download_btn)

        # STATUS
        self.status_label = QLabel("Pronto")

        self.addWidget(self.status_label)

        # ESTILO
        self.setStyleSheet("""
            QToolBar {
                background: #202124;
                spacing: 5px;
                padding: 5px;
                border: none;
            }

            QPushButton {
                background: #303134;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
            }

            QPushButton:hover {
                background: #3c4043;
            }

            QLineEdit {
                background: #303134;
                color: white;
                border: 1px solid #5f6368;
                border-radius: 15px;
                padding: 10px;
                font-size: 14px;
            }

            QLabel {
                color: white;
                padding-left: 10px;
            }
        """)

    def current_browser(self):
        return self.browser_window.tabs.currentWidget()

    def go_back(self):
        browser = self.current_browser()

        if browser:
            browser.back()

    def go_forward(self):
        browser = self.current_browser()

        if browser:
            browser.forward()

    def reload_page(self):
        browser = self.current_browser()

        if browser:
            browser.reload()

    def new_tab(self):
        self.browser_window.tabs.add_browser_tab()

    def navigate(self):
        browser = self.current_browser()

        if not browser:
            return

        url = self.url_bar.text().strip()

        # URL
        if "." in url and not url.startswith("http"):
            url = "https://" + url

        # PESQUISA GOOGLE
        elif not url.startswith("http"):
            url = (
                "https://www.google.com/search?q="
                + url.replace(" ", "+")
            )

        browser.setUrl(QUrl(url))

    def update_url(self, qurl):
        self.url_bar.setText(
            qurl.toString()
        )

    def set_loading(self, loading=True):
        if loading:
            self.status_label.setText(
                "Carregando..."
            )
        else:
            self.status_label.setText(
                "Pronto"
            )