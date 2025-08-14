from PySide6.QtGui import *
from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *
from core.modbus_conection import ModbusControl  



class Displays(QWidget):
    def __init__(self):
        super().__init__()
        self.modbus_conection_child= ModbusControl()

        # display 1
        self.title_temperature= QLabel("Temperatura S1:")
        self.temp_label = QLabel("--") # Quero o valor real
        led_font = QFont("DS-Digital", 20)
        self.temp_label.setFont(led_font)  
        self.temp_label.setStyleSheet("color: red; background-color: black;")
        # display 2
        self.title_temperature_ai2= QLabel("Temperatura S2:")
        self.temp_label_ai2 = QLabel("--") # Quero o valor real
        led_font_ai2 = QFont("DS-Digital", 20)
        self.temp_label_ai2.setFont(led_font_ai2)  
        self.temp_label_ai2.setStyleSheet("color: red; background-color: black;")
        # display 3
        self.title_temperature_ai3= QLabel("Temperatura S2:")
        self.temp_label_ai3 = QLabel("--") # Quero o valor real
        led_font_ai3 = QFont("DS-Digital", 20)
        self.temp_label_ai3.setFont(led_font_ai3)  
        self.temp_label_ai3.setStyleSheet("color: red; background-color: black;")
        # display 4
        self.title_temperature_ai4= QLabel("Temperatura S4:")
        self.temp_label_ai4 = QLabel("--") # Quero o valor real
        led_font_ai4 = QFont("DS-Digital", 20)
        self.temp_label_ai4.setFont(led_font_ai4)  
        self.temp_label_ai4.setStyleSheet("color: red; background-color: black;")


        self.timer = QTimer()
        self.timer.timeout.connect(self.update_all_temperatures)
        self.timer.start(2000)  # a cada 2s

    def update_all_temperatures(self):
        v1, v2, v3, v4 = self.read_temperature()
        self.temp_label.setText(str(v1) if v1 is not None else "ERRO")
        self.temp_label_ai2.setText(str(v2) if v2 is not None else "ERRO")
        self.temp_label_ai3.setText(str(v3) if v3 is not None else "ERRO")
        self.temp_label_ai4.setText(str(v4) if v4 is not None else "ERRO")

    def read_temperature(self):
        result = self.modbus_conection_child.read_ai(address=140, count=1, slave=0)
        result_ai2 = self.modbus_conection_child.read_ai(address=143, count=1, slave=0)
        result_ai3 = self.modbus_conection_child.read_ai(address=146, count=1, slave=0)
        result_ai4 = self.modbus_conection_child.read_ai(address=149, count=1, slave=0)

        val1 = result[0] if result else None
        val2 = result_ai2[0] if result_ai2 else None
        val3 = result_ai3[0] if result_ai3 else None
        val4 = result_ai4[0] if result_ai4 else None

        return val1, val2, val3, val4

   