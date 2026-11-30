#Criar uma exercicio para que vc Entre com um nº e exiba seu sucessor e antecessor

numero = int(input("Digite um numero: "))

#Aqui estamos definindo as operações que irão montar a nova variavel
sucessor = (numero + 1)
antecessor = (numero - 1)

#Vamos concatenar uma variavel com o texto string
print(f"O seu numero é: {numero}")
print(f"O antecessor é: {antecessor}")
print(f"O sucessor é: {sucessor}")


#Outra forma de fazer algo mais rápido