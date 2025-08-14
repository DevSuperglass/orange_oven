from pymodbus.client import ModbusTcpClient

""" Nessa classe contém uma função básica para fazer a conexão
e possui métodos para fazer a escrita nos Endereços de memória
selecionados no CLP """

class ModbusControl:
    def __init__(self, host='192.168.3.100', port=502):
        self.client = ModbusTcpClient(host, port=port)
        self.client.connect()

    def close(self):
        self.client.close()

        # Função básica para escrever na analogic input
    def connection_ai(self, endereco, valor):
        self.client.write_registers( endereco, [valor])

        # Função básica para escrever na analogic output
    def connection_ao(self, address, value):
        self.client.write_registers( address, [value])

    def read_ai(self, address, count=1, slave=0):
        response = self.client.read_holding_registers( address, count, slave)
        if not response.isError():
            return response.registers  # list of values
        else:
            return None
        

