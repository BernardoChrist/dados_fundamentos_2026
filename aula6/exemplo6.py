frutas = ["morango", "tangerina", "abacaxi", "uva"]

#o for vai percorrer ate o tamanho e len é uma função que diz a quantidade de itens que tem dentro da lista
#logo ele so vai percorrer ate o ln
for i in range(len(frutas)):
    print(i, frutas[i])


#usando o enumerate
#essa é a estrutura, e necessita de um indice e depois uma variavel para jogar os itens da lista dentro dess variavel fruta
for indice, fruta in enumerate(frutas):
    print(indice, fruta)