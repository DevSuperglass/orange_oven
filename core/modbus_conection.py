from pymodbus.client import ModbusTcpClient


"""nessa classe contém uma função básica para fazer a conexão e possui metodos para fazer a escrita nos Endereços de memória
selecionados no CLP"""
class ModbusControl:
    def __init__(self, host='192.168.3.100', port=502):
        self.client = ModbusTcpClient(host, port=port)
        self.client.connect()

    def close(self):
        self.client.close()



        # Função básica para escrever na analogic input
    def connection_ai(self,endereco,valor):
        self.client.write_registers(endereco, [valor])

        # Função básica para escrever na analogic output
    def connection_ao(self,address,value):
        self.client.write_registers(address, [value])
        