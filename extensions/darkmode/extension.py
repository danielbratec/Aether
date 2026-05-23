def load(browser):
    browser.setStyleSheet("""
        QMainWindow {
            background: #1e1e1e;
        }

        QToolBar {
            background: #2d2d2d;
            spacing: 5px;
        }

        QPushButton {
            background: #444;
            color: white;
            border: none;
            padding: 8px;
        }

        QLineEdit {
            background: #333;
            color: white;
            border: 1px solid #555;
            padding: 6px;
        }

        QTabWidget::pane {
            border: 0;
        }
    """)

    print("Dark Mode ativado")