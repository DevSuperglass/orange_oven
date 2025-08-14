from PySide6.QtWidgets import *
from PySide6.QtCore import *
import sys
from styles.stiles import * 
from core.modbus_conection import ModbusControl

""" Aqui está a estrutura gráfica dos botões PARA AJUSTE DA SAÍDA ANALÓGICA, e também contém as funçoes que por meio dos métodos do arquivo 
modbus_conection que, enviam os dados para os endereços do CLP por meio de comunicação TCP (com o protocolo MODBUS) """


class  TabAOControl(QWidget):
    def __init__(self):
        super().__init__()
        self.modbus = ModbusControl()

        self.setWindowTitle("QSplitter Example")
        self.setMinimumSize(400, 400)
        self.setMaximumSize(1300, 635)
        central_widget = QWidget()
        # self.setCentralWidget(central_widget)
        layout_all = QVBoxLayout(central_widget)
        splitter = QSplitter(Qt.Horizontal)# hierarquia 2


        # Panel 1
        panel1= QWidget()# hierarquia 3
        layout1= QVBoxLayout(panel1) # hierarquia 1
        layout1.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout1.addWidget(QLabel("Temperatura desejada"))
        self.btn1 = QLabel("Primeiro Setor")
        self.btn1.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
        layout1.addWidget(self.btn1)
        self.spinbox_ao1=QSpinBox()
        self.spinbox_ao1.setRange(4000, 20000)
        layout1.addWidget(self.spinbox_ao1)
        self.button_inc1 = QPushButton("Aumentar a Temperatura")# ¨%¨%
        self.button_inc1.setCheckable(True)
        self.button_inc1.setStyleSheet(BUTTON_ORANGE)
        self.button_inc1.clicked.connect(lambda:self.switch_ao_and_result("Incrementar",105,self.spinbox_ao1.value()))
        layout1.addWidget(self.button_inc1)
        self.button_dec1 = QPushButton("Diminuir a Temperatura")# ¨%¨%
        self.button_dec1.setCheckable(True)
        self.button_dec1.setStyleSheet(BUTTON_ORANGE)
        self.button_dec1.clicked.connect(lambda:self.switch_ao_and_result("Decrementar",105,self.spinbox_ao1.value()))
        layout1.addWidget(self.button_dec1)
        splitter.addWidget(panel1)

         # Panel 2
        panel2= QWidget()# hierarquia 3
        layout2= QVBoxLayout(panel2) # hierarquia 1
        layout2.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout2.addWidget(QLabel("Temperatura desejada"))
        self.btn2 = QLabel("Segundo Setor")
        self.btn2.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
        layout2.addWidget(self.btn2)
        self.spinbox_ao2=QSpinBox()
        self.spinbox_ao2.setRange(4000, 20000)
        layout2.addWidget(self.spinbox_ao2)
        self.Button_inc2 = QPushButton("Aumentar a Temperatura")# ¨%¨%
        self.Button_inc2.setCheckable(True)
        self.Button_inc2.setStyleSheet(BUTTON_ORANGE)
        self.Button_inc2.clicked.connect(lambda:self.switch_ao_and_result("Incrementar",115,self.spinbox_ao2.value()))
        layout2.addWidget(self.Button_inc2)
        self.Button_dec2 = QPushButton("Diminuir a Temperatura")# ¨%¨%
        self.Button_dec2.setCheckable(True)
        self.Button_dec2.setStyleSheet(BUTTON_ORANGE)
        self.Button_dec2.clicked.connect(lambda:self.switch_ao_and_result("Decrementar",115,self.spinbox_ao2.value()))
        layout2.addWidget(self.Button_dec2)
        splitter.addWidget(panel2)

        # Panel 3
        panel3= QWidget()# hierarquia 3
        layout3= QVBoxLayout(panel3) # hierarquia 1
        layout3.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout3.addWidget(QLabel("Temperatura desejada"))
        self.btn3 = QLabel("Terceiro Setor")
        self.btn3.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
        layout3.addWidget(self.btn3)
        self.spinbox_ao3=QSpinBox()
        self.spinbox_ao3.setRange(4000, 20000)
        layout3.addWidget(self.spinbox_ao3)
        self.button_inc3 = QPushButton("Aumentar a Temperatura")# ¨%¨%
        self.button_inc3.setCheckable(True)
        self.button_inc3.setStyleSheet(BUTTON_ORANGE)
        self.button_inc3.clicked.connect(lambda:self.switch_ao_and_result("Incrementar",125,self.spinbox_ao3.value()))
        layout3.addWidget(self.button_inc3)
        self.button_dec3 = QPushButton("Diminuir a Temperatura")# ¨%¨%
        self.button_dec3.setCheckable(True)
        self.button_dec3.setStyleSheet(BUTTON_ORANGE)
        self.button_dec3.clicked.connect(lambda:self.switch_ao_and_result("Decrementar",125,self.spinbox_ao3.value()))
        layout3.addWidget(self.button_dec3)
        splitter.addWidget(panel3)

        # Panel 4
        panel4 = QWidget()  # hierarquia 3
        layout4 = QVBoxLayout(panel4)  # hierarquia 1
        layout4.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout4.addWidget(QLabel("Temperatura desejada"))
        self.btn4 = QLabel("Quarto Setor")
        self.btn4.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
        layout4.addWidget(self.btn4)
        self.spinbox_ao4 = QSpinBox()
        self.spinbox_ao4.setRange(4000, 20000)
        layout4.addWidget(self.spinbox_ao4)
        self.button_inc4 = QPushButton("Aumentar a Temperatura")  # ¨%¨%
        self.button_inc4.setCheckable(True)
        self.button_inc4.setStyleSheet(BUTTON_ORANGE)
        self.button_inc4.clicked.connect(lambda: self.switch_ao_and_result("Incrementar",135,self.spinbox_ao4.value()))  # Alterado o endereço para 135
        layout4.addWidget(self.button_inc4)
        self.button_dec4 = QPushButton("Diminuir a Temperatura")  # ¨%¨%
        self.button_dec4.setCheckable(True)
        self.button_dec4.setStyleSheet(BUTTON_ORANGE)
        self.button_dec4.clicked.connect(lambda: self.switch_ao_and_result("Decrementar",135,self.spinbox_ao4.value()))  # Alterado o endereço para 135
        layout4.addWidget(self.button_dec4)
        splitter.addWidget(panel4)



        layout_all.addWidget(splitter)
        self.setLayout(layout_all)


        splitter.setSizes([100,100,100,100])


        for panel in [panel1,panel2,panel3,panel4]:
            panel.setStyleSheet("background-color: white;")



    #Essa função permite eu selecionar a AO e aumentar ou diminuir a temperatura.
    def switch_ao_and_result(self, action, number,output_range):
        print(action, number)
        mapa= {
              "AO1": 105,
              "AO2": 115,
              "AO3": 125,
              "AO4": 135
        }    
        print(output_range)
          # verifica se o botão Incrementar foi clicado
        if action == "Incrementar":
            self.modbus.connection_ao((number - 10), 3)
            print(f"Button {number} clicked")
            QTimer.singleShot(200, lambda: self.modbus.connection_ao(number,output_range))
            self.modbus.connection_ao((number - 4), 0)  # desativando o modo decrementar
            self.modbus.connection_ao((number - 5), 3)
            if self.button_inc3.isChecked():
                self.pulsar_botao_temporario(self.button_inc3)

                # verifica se o botão Decrementar foi clicado
        elif action == "Decrementar":  # Aqui o result esta representando se incrementa ou decrementa
            self.modbus.connection_ao((number - 10), 3)  # decrementa
            QTimer.singleShot(200, lambda: self.modbus.connection_ao(number, output_range))
            self.modbus.connection_ao((number - 5), 0)  ##desativando o modo incrementar
            self.modbus.connection_ao((number - 4), 3)  # incrementa
            if self.button_inc3.isChecked():
                print("Botão decrementa!")
                self.pulsar_botao_temporario(self.button_inc3)

    #Essa função permite a alteração de cor  ao clicar no botão
    def pulsar_botao_temporario(self,botao):
        botao.setStyleSheet(BUTTON_ORANGE_CLICKED)
        QTimer.singleShot(250, lambda: botao.setStyleSheet(BUTTON_ORANGE))



# app = QApplication(sys.argv)
# window = TabAOControl()
# window.show()
# sys.exit(app.exec())        


