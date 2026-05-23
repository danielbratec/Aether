from PyQt6.QtWidgets import QMessageBox


def load(browser):
    QMessageBox.information(
        browser,
        "Extensão",
        "Bem-vindo ao Bratec Browser!"
    )