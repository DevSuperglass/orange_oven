from PySide6.QtWidgets import *
# from ui.tab_ao_control import TabAOControl # painel.py tem o script atual 
from ui.pictures import TabPicture
from ui.painel import TabAOControl 



"""Essa é a janela  que herda todas as classes para serem exibidas."""
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Forno Laranja")
        # self.resize(650, 450)# Aqui consiguimos definir o valor do tamanho inicial da janela, tem outros métodos possiveis além desse. 
        self.setMinimumSize(650, 450)
        self.setMaximumSize(1300, 635)


        self.tabs = QTabWidget()
        self.tabs.addTab(TabPicture(), "Início")
        # self.tabs.addTab(TabAIControl(), "Entradas Analógicas")
        self.tabs.addTab(TabAOControl(), "Saídas Analógicas")
        self.setCentralWidget(self.tabs) 
