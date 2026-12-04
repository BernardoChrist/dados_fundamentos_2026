#Leia um número e retorne como resposta se ele é positivo, negativo ou zero.

numero = int(input("Digite um número: "))

if numero > 0:
    print(f"Você digitou o número {numero} e ele é positivo")

elif numero < 0:
    print(f"Você digitou o número {numero} e ele é negativo")

else:
    print(f"Você digitou o número {numero} e ele é zero")