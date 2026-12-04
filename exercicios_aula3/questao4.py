#Escreva um programa que funcione como uma calculadora simples de soma (+), subtração(-), multiplicação(*) e divisão(/)

print("Teremos uma calculadora simples")
numero1 = float(input("Digite um número: "))
numero2 = float(input("Digite outro número: "))
operacao = int(input("Digite 1 para soma, 2 para subtração, 3 para multiplicação, 4 para divisão: "))

match operacao:
    case 1:
        soma = numero1 + numero2
        print(f"\nSua soma é: {soma: .2f}")

    case 2:
        subtracao = numero1 - numero2
        print(f"\nSua subtração é: {subtracao: .2f}")
        
    case 3:
        multiplicacao = numero1 * numero2
        print(f"\nSua multiplicação é: {multiplicacao: .2f}")

    case 4:
        divisao = numero1 / numero2
        print(f"\nSua divisão é: {divisao: .2f}")

print("\nFim da operação")

