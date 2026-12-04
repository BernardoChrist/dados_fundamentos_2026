#aqui nos vamos importar uma função
import random
#a função random com o .randint, ela gera um numero aleatorio no intervalo que estiver dentro do parenteses.
#a função sempre espera o valor inicial e o valor final, esse vai ser o range do sorteio
numero_secreto = random.randint(1, 100)
tentativas = 0

print("Programa de Tentativas de acerto de um número")

while True:
    palpite = int(input("Digite um número como seu palpite: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Você acertou o número {numero_secreto} com {tentativas} tentativas")
        break
    elif palpite < numero_secreto:
        print("Errou\nDica: o número é maior")
    else:
        print("Errou!\nDica: o número é menor")