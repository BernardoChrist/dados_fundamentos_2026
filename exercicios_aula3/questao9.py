#9) Faça um algoritmo que leia um número e retorne como resposta se ele é par ou impar

numero = float(input("Digite um número maior que zero: "))

if numero % 2 == 0:
    print(f"O número {numero} é par")

elif numero % 2 != 0:
    print(f"O número {numero} é impar")

else:
    print(f"O número {numero} é inválido")
