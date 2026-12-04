#Criar um algoritmo que leia dois números inteiros e imprima a seguinte saída:
#Dividendo, Divisor, Quociente e Resto

#Vou usitlizar o try except para uma forma de tratamento
#A ideia é não deixar o usuario inserir letra ou caracter e tem que ser um numero diferente de 0 no divisor

try:
    dividendo = int(input("Insira um número inteiro para ser o dividendo: "))
    divisor = int(input("Insira um número inteiro para ser o divisor: "))

    quociente = dividendo // divisor
    resto = dividendo % divisor

    print(f"O dividendo da sua operação é {dividendo} e o divisor é {divisor}")
    print(f"O quociente da operação é {quociente}")
    print(f"O resto da operação é {resto}")

#Utilizar o ValueError para so aceitar valor numerico
except ValueError:
    print("Erro: digite apenas números inteiros.")

#Utilizar o ZeroDivisionError para não aceitar o numero zero no divisor
except ZeroDivisionError:
    print("Erro: não é possível dividir por zero.")
