from PySide6.QtWidgets import QMainWindow, QTabWidget 
from ui.tab_ai_control import TabAIControl
from ui.tab_ao_control import TabAOControl
from ui.pictures import TabPicture


"""Essa é a janela  que herda todas as classes para serem exibidas."""
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Forno Laranja")
        self.resize(800, 500)# Aqui consiguimos definir o valor do tamanho inicial da janela, tem outros métodos possiveis além desse. 

        self.tabs = QTabWidget()
        self.tabs.addTab(TabPicture(), "Imagem do programa")
        self.tabs.addTab(TabAIControl(), "Entradas Analógicas")
        self.tabs.addTab(TabAOControl(), "Saídas Analógicas")
        self.setCentralWidget(self.tabs) 
