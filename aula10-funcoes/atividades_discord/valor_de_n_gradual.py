# Faça um programa para imprimir:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# ...
# 1 2 3 4 5 ... n-2 n-1 n
# Para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha.

def imprimir_linhas(numero: int):
    linha = ""
    for n in range(1, numero + 1):
        linha += f"{n} "
        print(linha.strip())


valor_digitado = int(input("Digite um número inteiro e vamos mostrar na tela: "))
imprimir_linhas(valor_digitado)