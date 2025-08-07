from PySide6.QtGui import *
from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *

"""Aqui está a imagem inicial, onde prentende-se inserir os valores de temperatura em tempo real, com uma imagem prefigurando o 
forno laranja; a ideia é que os valores sem expostos em display na janela"""
class TabPicture(QWidget):
    def __init__(self):
        super().__init__()
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)

        self.original_pixmap = QPixmap("ui/resources/image_orange_oven.png")

        # Layout centralizado
        center_layout = QVBoxLayout()
        center_layout.addStretch()
        center_layout.addWidget(self.image_label)
        center_layout.addStretch()

        self.setLayout(center_layout)

    def resizeEvent(self, event):
        super().resizeEvent(event)

        # Calcula novo tamanho proporcional ao widget
        available_width = self.width() * 0.7  # Ajuste o percentual se quiser
        available_height =self.height() * 0.8  # Calcula quanto espaço a imagem pode ocupar no novo tamanho da

        # Redimensiona mantendo proporção original
        scaled_pixmap = self.original_pixmap.scaled(
            available_width, available_height,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.image_label.setPixmap(scaled_pixmap)
  