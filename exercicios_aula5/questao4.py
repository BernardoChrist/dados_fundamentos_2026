#Peça ao usuário para digitar uma string e verifique se ela é um palíndromo (lê-se igual de trás para frente) usando for.

#nesse caso estamos removendo as letras maiusculas da palavra com o Lower e também removendo espaços no inicio e no fim com o Strip
palavra = input("Digite uma palavra: ").strip().lower()
palavra_invertida = ""

for i in palavra:
    #nesse caso vai pegar a letra que esta no i e guardar na palavra_invertida
    #as letras entram no final da palavra, então a palavra já vai ficar de trás para frente, pois colocamos i na frente da palavra
    palavra_invertida = i + palavra_invertida

#Tudo abaixo fica FORA do laço for
print(f"A palavra {palavra} de trás para frente fica: {palavra_invertida}.")

if palavra_invertida == palavra:
    print("Ela é uma palavra palíndromo.")

else: 
    print("Ela não é uma palavra palíndromo.")