
frutas = ["morango", "tangerina", "abacaxi", "uva"]

#uma das formas de adicionar um item a lista, mas essa maneira não é muito usual
frutas = frutas + ["carambola"]
print(frutas)

#usar o append para adicionar um item no final da lista
frutas.append("laranja")
print(frutas)

#usar o insert para adicionar em uma determinada posição da lista, então temos que colocar a posição antes do item a ser incluido
frutas.insert(0, "banana")
print(frutas)

#sempre que formos fazer um input dentro de uma lista, usamos o apend e dentro dele colocamos a estrutura do input
frutas.append(input("Digite uma fruta a ser inserida na lista: "))
print(frutas)

#para remover um item usamos o remove e falamos qual item será removido
frutas.remove("uva")

#pode ser usado para remover o ultimo item da lista, ai se usa o pop
frutas.pop()




