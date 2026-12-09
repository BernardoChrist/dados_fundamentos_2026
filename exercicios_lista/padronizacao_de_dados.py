#Na lista abaixo retire os espaços e transforme em maiúsculo
#produtos = ['Fogão',' Geladeira','Kindle','Som']

produtos = [' Fogão',' Geladeira','Kindle ',' Som']

produtos_limpos = []

#vamos percorrer a lista original de produtos.
#criamos uma nova lista vazia para ir adicionando os itens formatados
for produto in produtos:
    #o append vai adicionar o produto na nova lista vazia, tratado com o Strip (remover os espaços) e o Upper (transformar em maiusculo)
    produtos_limpos.append(produto.strip().upper())

print(produtos)
print(produtos_limpos)