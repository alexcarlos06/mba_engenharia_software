# === Encapsulamento ===

# Encapsular e esconder detalhes internos e expor metodos controlados.
class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.__saldo = saldo_inicial  # Dois underscores indicam atributo privado.

    def get_saldo(self):
        # Getter permite leitura controlada do saldo.
        return self.__saldo

    def depositar(self, valor):
        # O metodo protege o objeto contra valores invalidos.
        if valor <= 0:
            print("O valor de deposito deve ser positivo.")
            return

        self.__saldo += valor

    def sacar(self, valor):
        # A regra de saque fica centralizada na propria conta.
        if valor <= 0 or valor > self.__saldo:
            print("Saldo insuficiente ou valor invalido.")
            return

        self.__saldo -= valor


conta = ContaBancaria("Maria", 500)
print(conta.get_saldo())

conta.depositar(200)
conta.sacar(100)
print(conta.get_saldo())

# Acesso direto nao deve ser usado:
# print(conta.__saldo)
