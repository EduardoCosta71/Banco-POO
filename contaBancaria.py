class ContaBancaria:
    def __init__(self, nomCliente, numConta, saldo):
        self.nomCliente = nomCliente
        self.numConta = numConta
        self.saldo = saldo
        
    def sacar(self, valor):
        if self.saldo <= 0:
           self.saldo -= valor
           print("Saque realizado!")
        else:
            print("Saldo insulficiente.")
             
    def depositar(self, valor):
        self.saldo += valor
        print("Deposito realizado com sucesso!")
        
    def mostrarSaldo(self):
        print("Cliente: ", self.nomCliente)
        print("Conta: ", self.numConta)
        print("Saldo: ", self.saldo)
        
        pass
        
        
class Poupanca (ContaBancaria):
    def __init__(self, nomCliente, numConta, saldo, diaRendimento):
        super().__init__(nomCliente, numConta, saldo)
        self.diaRendimento = diaRendimento
        
        def calcularNovoSaldo(self, taxa):
            rendimento = self.saldo * taxa
            self.saldo += rendimento
            print("rendimento aplicado: ", rendimento)
       
            pass
            
        
class ContaEspecial(ContaBancaria):
    def __init__(self, nomCliente, numConta, saldo, limite):
        super(). __init__(nomCliente, numConta, saldo)
        self.limite = limite
    
    def sacar(self, valor):
        if valor <= (self.saldo + self.limite):
            self.saldo -= valor
            print("Saque Realizado com sucesso!")
            
        else: 
            print("Saldo insulficiente mesmo com limite.")
        
    pass
        
        
        
c1 = ContaBancaria ("Eduardo", 1, 100)
c2 = ContaBancaria ("TutiFruti", 2, 300, 200)

c1.sacar(50)
c2.sacar(150)

print("---------")

c1.mostrarSaldo()
c2.mostrarSaldo()

print(c1.saldo)
    
        
    
    

            
            
        
        


        
