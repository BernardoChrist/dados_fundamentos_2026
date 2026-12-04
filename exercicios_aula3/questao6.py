#Faça um programa para que leia a idade e o nome de um jogador de futebol.
#Categorias:
#De 10-17: categorias de base
#18-40: profissional
#acima de 40: master

nome = input("\nOlá jogador!\nDigite o seu nome: ")
idade = int(input("Digite sua idade: "))

if 10 >= idade <= 17:
    print(f"\nVocê jogará na categoria de base.\nBem vindo {nome}")

elif 18 >= idade <= 40:
    print(f"\nVocê jogará na categoria profissional.\nBem vindo {nome}")

else:
    print(f"\nVocê jogará na categoria master.\nBem vindo {nome}")
 