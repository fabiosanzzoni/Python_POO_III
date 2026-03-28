class ContaBancaria:
    def __init__(self, titular, saldo):
        self.__titular = titular
        self.__saldo = saldo

    def depositar(self, deposito):
        if deposito > 0:
            self.__saldo += deposito
            print(f"Depositados R${deposito:.2f} com sucesso!")

    def sacar(self, valor):
        if valor > 0:
            if valor <= self.__saldo:
                self.__saldo -= valor
                print(f"Você sacou R$ {valor:.2f} da conta!")
            else:
                diferenca = valor - self.__saldo
                print(f"Saldo insuficiente! Faltam {diferenca:.2f}!")
        else:
            print("Digite um valor de saque válido!")

    def exibir_saldo(self):
        print(f"Saldo: R$ {self.__saldo:.2f}")

joserico = ContaBancaria("Adamastor Silvério", 3000)

joserico.depositar(4000)
joserico.sacar(-10000)
joserico.exibir_saldo()
