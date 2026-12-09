# Faça um programa para imprimir:
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# ...
# n n n n n n n n
# Para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha.

def imprimir_inteiro(numero:int):
    for n in range(1, numero + 1):
        print(f"{n} " * n)

valor_digitado = int(input("Digite um número inteiro e vamos mostrar na tela: "))
imprimir_inteiro(valor_digitado)