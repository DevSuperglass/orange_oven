from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import *
import time
from core.modbus_conection import ModbusControl
from styles.stiles import * 

"""Funcionamento semelhante ao do script tab_ai_control, lá tem uma descrição de funcionamento"""

class TabAOControl(QWidget):
    def __init__(self):
        super().__init__()
        self.receive_modbus_out= ModbusControl()
        layout_out= QVBoxLayout()
        layout_out.setAlignment(Qt.AlignTop | Qt.AlignRight)
        layout_out.addWidget(QLabel("Selecionar a analogic output:"))
        self.combo_saida = QComboBox()
        self.combo_saida.addItems(["AO1", "AO2", "AO3", "AO4"])
        self.layout_out_temp = QLabel("Temperatura desejada:")
        layout_out.addWidget(self.combo_saida, alignment=Qt.AlignRight)  # alinhamento gráfico
        layout_out.addWidget(self.layout_out_temp, alignment=Qt.AlignRight)
        self.layout_out_temp_select = QSpinBox()  # seleção de temperatura
        self.layout_out_temp_select.setRange(4000, 20000)
        layout_out.addWidget(self.layout_out_temp_select)
        self.layout_out_incre = QPushButton("Aumentar temperatura")  # A partir daqui entra os pushButtom
        self.layout_out_incre.setCheckable(True)
        self.layout_out_incre.setStyleSheet(BUTTON_ORANGE)
        self.layout_out_incre.clicked.connect(lambda: self.switch_ao_and_result("Incrementar"))
        self.layout_out_decre = QPushButton("Diminuir temperatura")
        self.layout_out_decre.setCheckable(True)
        self.layout_out_decre.setStyleSheet(BUTTON_ORANGE)
        self.layout_out_decre.clicked.connect(lambda: self.switch_ao_and_result("Decrementar"))
        layout_out.addWidget(self.layout_out_incre)
        layout_out.addWidget(self.layout_out_decre)

        container = QHBoxLayout()
        container.addLayout(layout_out, 1.4)
        self.setLayout(container)

    def switch_ao_and_result(self, result: bool):
        saida = self.combo_saida.currentText()
        mapa_saida = {
            "AO1": 105,
            "AO2": 115,
            "AO3": 125,
            "AO4": 135
        }


        adress_ao = mapa_saida.get(saida)
        valor_range = self.layout_out_temp_select.value()
        if result == "Incrementar":  # aqui o result esta representando se incrementa ou decrementa
            self.receive_modbus_out.connection_ao((adress_ao - 10), 3)  # incrementa
            print(adress_ao - 10)
            # time.sleep(0.2)
            # self.receives_modbus.connection_ao(adress_ao,valor_range)
            QTimer.singleShot(200, lambda: self.receive_modbus_out.connection_ao(adress_ao,
                                                                              valor_range))  # delay e escrita nos endereços
            # esse delay diferente de time.sleep ele não trava a interface gráfica
            self.receive_modbus_out.connection_ao((adress_ao - 4), 0)  # desativando o modo decrementar
            self.receive_modbus_out.connection_ao((adress_ao - 5), 3)  # incrementa
            print(adress_ao - 5)
            if self.layout_out_incre.isChecked():
                print("Botão incrementa!")
                self.pulsar_botao_temporario(self.layout_out_incre)

        elif result == "Decrementar":  # Aqui o result esta representando se incrementa ou decrementa
            self.receive_modbus_out.connection_ao((adress_ao - 10), 3)  # decrementa
            QTimer.singleShot(200, lambda: self.receive_modbus_out.connection_ao(adress_ao, valor_range))
            self.receive_modbus_out.connection_ao((adress_ao - 5), 0)  ##desativando o modo incrementar
            print(adress_ao - 4)
            self.receive_modbus_out.connection_ao((adress_ao - 4), 3)  # incrementa
            print(adress_ao - 4)
            if self.layout_out_decre.isChecked():
                print("Botão decrementa!")
                self.pulsar_botao_temporario(self.layout_out_decre)


    def pulsar_botao_temporario(self,botao):
        botao.setStyleSheet(BUTTON_ORANGE_CLICKED)
        QTimer.singleShot(250, lambda: botao.setStyleSheet(BUTTON_ORANGE))