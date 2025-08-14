from PySide6.QtGui import *
from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *
from core.modbus_conection import ModbusControl
from ui.displays import Displays


"""Aqui está a imagem inicial, onde prentende-se inserir os valores
de temperatura em tempo real, com uma imagem prefigurando o 
forno laranja; a ideia é que os valores sem expostos em display na janela"""

class TabPicture(QWidget):
    def __init__(self):
        super().__init__()

        self.modbus_conection= ModbusControl()
        self.display_connection= Displays()
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignBottom|Qt.AlignRight)
        self.original_pixmap = QPixmap("ui/resources/image_orange_oven.png")

        self.display=QVBoxLayout()    # ordem com que adicionamos as Widgets é também a ordem de aparição delas.
        self.display.setAlignment(Qt.AlignTop | Qt.AlignLeft)     
        self.display.addWidget(self.display_connection.title_temperature)
        self.display.addWidget(self.display_connection.temp_label)
        
        self.display2=QVBoxLayout() 
        self.display2.setAlignment(Qt.AlignTop | Qt.AlignLeft)   
        self.display2.addWidget(self.display_connection.title_temperature_ai2)
        self.display2.addWidget(self.display_connection.temp_label_ai2)

        self.display3=QVBoxLayout() 
        self.display3.setAlignment(Qt.AlignTop | Qt.AlignRight)   
        self.display3.addWidget(self.display_connection.title_temperature_ai3)
        self.display3.addWidget(self.display_connection.temp_label_ai3)

        self.display4=QVBoxLayout() 
        self.display4.setAlignment(Qt.AlignTop | Qt.AlignRight)   
        self.display4.addWidget(self.display_connection.title_temperature_ai4)
        self.display4.addWidget(self.display_connection.temp_label_ai4)


        displays_row = QVBoxLayout()
        displays_row.setAlignment(Qt.AlignTop | Qt.AlignLeft)  # Alinha no topo à esquerda.


        # Adiciona os layouts individuais dos displays
        displays_row.addLayout(self.display,1.1)        
        displays_row.addLayout(self.display2,1.1)
        displays_row.addLayout(self.display3,1.1)
        displays_row.addLayout(self.display4,1.1)


        # Layout centralizado
        center_layout = QHBoxLayout()
        center_layout.addStretch()
        center_layout.addWidget(self.image_label,1.6)
        center_layout.addLayout(displays_row)
        center_layout.addStretch()


        self.setLayout(center_layout)


    # Função para ajustes de widgets dentro da janela.
    def resizeEvent(self, event):
        super().resizeEvent(event)
        available_width = self.width() * 1.2 
        available_height = (self.height() * 1.9)-     self.display_connection.temp_label.height() - 30      # leave space for display
        available_height = (self.height() * 1.9)- self.display_connection.temp_label_ai2.height() - 30  # leave space for display
        available_height = (self.height() * 1.9)- self.display_connection.temp_label_ai3.height() - 30  # leave space for display
        available_height = (self.height() * 1.9)- self.display_connection.temp_label_ai4.height() - 30  # leave space for display

        scaled_pixmap = self.original_pixmap.scaled(
            available_width, available_height,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.image_label.setPixmap(scaled_pixmap)
