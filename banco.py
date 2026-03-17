from contaBancaria import ContaBancaria

conta1 = ContaBancaria (1, 1.0, 0)

valor = float(input("Digite o valor a ser sacado:"))
conta1.sacar(valor)