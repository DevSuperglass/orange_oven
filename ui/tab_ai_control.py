from PySide6.QtWidgets import *
from PySide6.QtCore import Qt, QTimer
import time
from core.modbus_conection import ModbusControl
from styles.stiles import * 

#############     OBSERVAÇÃO
############ Esse script não está mais sendo chamado na interface pois, o processo que ela executava foi automatizado no ladder. 



""" Aqui está a estrutura gráfica dos botões de AI, e também contém as funçoes que por meio dos métodos do arquivo modbus_conection 
enviam os dados para os endereços do CLP por meio de comunicação TCP (com o protocolo MODBUS) """


class TabAIControl(QWidget):
    def __init__(self):
        super().__init__()
        self.receives_modbus= ModbusControl()
        layout_in= QVBoxLayout()
        layout_in.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout_in.addWidget(QLabel("Selecione a analogic input:"))
        self.combo_endereco = QComboBox()
        self.combo_endereco.addItems(["AI1", "AI2", "AI3", "AI4"])  # Seleção de AI
        layout_in.addWidget(self.combo_endereco, alignment=Qt.AlignLeft)  # Alinhamento gráfico
        self.layout_in_switch_label = QLabel("Leitura da entrada analógica:")
        self.layout_in_switch_on = QPushButton("Ativar")  # A partir daqui entra os pushButtom
        self.layout_in_switch_on.setCheckable(True)
        self.layout_in_switch_on.setStyleSheet(BUTTON_ORANGE)
        self.layout_in_switch_on.clicked.connect(lambda: self.switch_ai_and_activate("ativado"))
        self.layout_in_switch_off = QPushButton("Desativar")
        self.layout_in_switch_off.setCheckable(True)
        self.layout_in_switch_off.setStyleSheet(BUTTON_ORANGE)
        self.layout_in_switch_off.clicked.connect(lambda: self.switch_ai_and_activate("desativado"))
        layout_in.addWidget(self.layout_in_switch_label)
        layout_in.addWidget(self.layout_in_switch_on)
        layout_in.addWidget(self.layout_in_switch_off)
        
        container = QHBoxLayout()
        container.addLayout(layout_in, 1.4)
        self.setLayout(container)

        # widget_overall= QWidget()
        # widget_overall.setLayout(container)
       

     # AI
    def switch_ai_and_activate(self, ativar):  # o ativar está recebendo o valor da função lambda
        entrada = self.combo_endereco.currentText()  # Essa variável pega o valor selecionado no combo_endereco
        mapa_entrada = {
            "AI1": 0,
            "AI2": 1,
            "AI3": 2,
            "AI4": 3
        }
        
        adress_ai = mapa_entrada.get(
            entrada)  # Essa variável recebe o valor do dicionário conforme o get do valor inserido no combo_saida
        if ativar == "ativado":
            if self.layout_in_switch_on.isChecked():
                print("Botão ativado!")
                self.pulsar_botao_temporario(self.layout_in_switch_on)
            self.receives_modbus.connection_ai(adress_ai, 3)
        elif ativar == "desativado":
            if self.layout_in_switch_off.isChecked():
                print("Botão desativado!")
                self.pulsar_botao_temporario(self.layout_in_switch_off)
            self.receives_modbus.connection_ai(adress_ai, 8)  # 16 8 4 2 1 (MW0.X3 = 8) valor que deve ser mantido por conta do endereço ladder


    def pulsar_botao_temporario(self,botao):
        botao.setStyleSheet(BUTTON_ORANGE_CLICKED)
        QTimer.singleShot(250, lambda: botao.setStyleSheet(BUTTON_ORANGE))
