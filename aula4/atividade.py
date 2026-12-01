nome = input("\nNome do cliente: ")
saldo_conta = float(input("Digite o saldo do cliente: "))
saque = float(input("Digite o valor do saque: "))

if saque <= 0:
    print("Saque inválido")

elif saque > saldo_conta:
    print("Valor insuficiente para realizar o saque")

else:
    #saldo -= saque
    saldo_conta = saldo_conta - saque
    print(f"\nSaque realizado com sucesso!\nO seu saldo atual é de R${saldo_conta: .2f}")