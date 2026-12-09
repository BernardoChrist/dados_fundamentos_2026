#Remover todos os elementos de um determinado valor digitado de uma lista

numeros = [1,6,7,9,6,2,1,11,65,23,41,78,51,21]

numero_a_remover = int(input("\nDigite o número que você quer remover da lista: "))

for n in numeros:
    if n == numero_a_remover:
        numeros.remove(numero_a_remover)
        print("Número removido da lista")

print(f"A nova lista é: {numeros}")
