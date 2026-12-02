#Leia a idade de uma determinada quantidade de pessoas que também deverá ser informada pelo usuário 
# e diga no final quantos são de maior e menor idade.


repetidor = 0
menor_idade = 0
maior_idade = 0

pessoas = int(input("\nDigite a quantidade de pessoas, vamos identificar quantas são de maior e quantas são de menor\n"))

while repetidor <= pessoas:
    idade_pessoa = int(input(f"Digite a idade da {repetidor + 1}ª pessoa: "))
    if idade_pessoa <= 17:
        menor_idade = menor_idade + 1
    else: maior_idade = maior_idade + 1
    repetidor = repetidor + 1
else:
    print(f"\nQuantidade de pessoas maior de idade: {maior_idade}\nQuantidade de pessoas menores de idade: {menor_idade}")

    