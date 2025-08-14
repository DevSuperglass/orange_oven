from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
import sys

""" main.py (nível raiz)
Ponto de entrada do programa.
Cria e exibe a janela principal via MainWindow()."""

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

